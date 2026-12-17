# r2_ps6_rev_ex_jump__1530_g0

__1530 with gamma = 0: jump days dropped, not followed.

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.94 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.57 / 0.57 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.99 / 0.99 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 12% / -2% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 0.74 |
| IC t-stat (Newey-West, 10 lags) | 2.04 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 2.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.53 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.17 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | 0.41% |
| daily turnover | 18.0% |
| cost-model cost a year | 5.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.63% / 1.31% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.68 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.94 | 0.68 |
| residual Sharpe after momentum and reversal | 0.57 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 0.72 |
| rank IC x 100 | 0.33 | 0.46 |
| IC t-stat | 2.04 | 2.26 |
| P&L t-stat, gross, unsmoothed | 2.53 | 2.05 |
| Sharpe, gross, best-net half-life | 0.75 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.05 |
| best-net half-life | 10 | 20 |
| style R² | 0.62 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.94 | **0.57** | 0.01 | 0.86 | 0.77 |
| unsmoothed (h0) | 0.94 | 0.57 | 0.01 | 0.86 | 0.77 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.37 | 0.06 | -0.11 | 0.06 | 0.23 | -0.23 | -0.69 | -0.04 | -0.26 | 0.11 | 0.24 | 0.15 | 0.05 | -0.02 | 0.62 | -1.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.17 | 0.94 | -4.33% | 7.57% | 60.1% |
| 2 | -0.30 | 0.88 | -1.13% | 4.20% | 33.4% |
| 5 | -0.04 | 0.81 | -0.14% | 3.01% | 23.9% |
| 10 | 0.11 | 0.75 | 0.41% | 2.27% | 18.0% |
| 20 | 0.08 | 0.57 | 0.34% | 1.69% | 13.4% |
| 40 | -0.05 | 0.31 | -0.20% | 1.27% | 10.1% |
| 60 | -0.14 | 0.17 | -0.61% | 1.10% | 8.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | -0.01 | 0.00 | -0.04 | -0.08 | -0.13 | -0.13 | -0.09 | -0.05 | 0.03 | 0.09 | 0.08 | 0.06 | -0.01 | -0.06 | -0.03 | 0.01 | -0.10 | -0.13 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 2.29 | -2.56 | 2.29 | -2.56 | 1.73 | 0.56 |
| 2013 | 0.56 | 2.64 | -2.97 | 2.64 | -2.97 | 0.97 | -0.46 |
| 2014 | 0.23 | 0.19 | -3.23 | 0.19 | -3.23 | -0.63 | -1.47 |
| 2015 | 0.56 | 1.24 | -1.81 | 1.24 | -1.81 | -0.39 | -1.16 |
| 2016 | 0.06 | 0.71 | -2.26 | 0.71 | -2.26 | 1.12 | 0.19 |
| 2017 | 0.68 | 1.20 | -2.79 | 1.20 | -2.79 | 1.56 | 0.43 |
| 2018 | 0.34 | 1.26 | -2.58 | 1.26 | -2.58 | 0.29 | -0.76 |
| 2019 | -0.50 | -0.87 | -4.14 | -0.87 | -4.14 | 1.69 | 0.69 |
| 2020 | 1.16 | 2.08 | 1.17 | 2.08 | 1.17 | 1.21 | 0.92 |
| 2021 | 0.05 | 0.18 | -1.46 | 0.18 | -1.46 | 1.04 | 0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.94

- Top 1% of name-days: 45% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 3.52% against 3.49%).
- Against the market: long side 1.72% a year (Sharpe 0.86), short side 1.77% (Sharpe 0.98; positive = its names lagged the market); long share 49%. Raw: long 9.57%, short -6.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 1.71% | 1.24 | 0.34 |
| mid | 30% | 1.05% | 0.70 | 0.34 |
| high | 21% | 0.72% | 0.49 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.054% | -1.6% | 2285 |
| GCO@2004-01-02 | GCO | 0.035% | 1.0% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.032% | -0.9% | 545 |
| CWEI@2004-01-02 |  | -0.029% | -0.8% | 1336 |
| NAHC@2005-04-21 | HOLI | 0.027% | 0.8% | 2390 |
| STRP@2013-08-01 |  | -0.026% | -0.7% | 564 |
| X@2004-01-02 | X | -0.026% | -0.7% | 2517 |
| ICPT@2004-01-02 | ICPT | -0.025% | -0.7% | 2013 |
| KOP@2006-02-01 | KOP | 0.025% | 0.7% | 2496 |
| INSM@2004-01-02 | INSM | 0.025% | 0.7% | 2054 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00081 | 281.1% | -0.2265% | -0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00063 | 295.4% | 0.1874% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00178 | 95.2% | -0.1696% | -0.5% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00068 | 229.0% | -0.1554% | -0.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00111 | 134.8% | -0.1499% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00097 | 145.0% | 0.1402% | 0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00068 | 193.5% | 0.1308% | 0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00056 | 230.9% | -0.1282% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00096 | 130.4% | 0.1253% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00104 | 119.6% | 0.1245% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.18 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **2,522**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
