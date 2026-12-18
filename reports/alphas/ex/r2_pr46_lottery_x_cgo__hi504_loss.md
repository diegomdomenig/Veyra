# r2_pr46_lottery_x_cgo__hi504_loss

Lot x min(xr(gain against the 504-session high), 0) (plateau).

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.04** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.89 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.15 / 0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -18% / 14% / 3% |
| rank IC (1 session ahead), mean | 0.0051 |
| IC information ratio, annualised | 2.21 |
| IC t-stat (Newey-West, 10 lags) | 6.96 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0051 / 6.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.53 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.42 |
| Sharpe, net, traded one session later | 0.47 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | 0.91% |
| daily turnover | 5.7% |
| cost-model cost a year | 2.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.17% / 0.70% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.66.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.04 | 0.58 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.84 | 0.52 |
| residual Sharpe after momentum and reversal | 0.89 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 1.15 | 0.68 |
| rank IC x 100 | 0.51 | 0.67 |
| IC t-stat | 6.96 | 6.38 |
| P&L t-stat, gross, unsmoothed | 2.53 | 1.64 |
| Sharpe, gross, best-net half-life | 1.01 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 | 0.20 |
| best-net half-life | 10 | 10 |
| style R² | 0.27 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.04 | **0.89** | -0.05 | 0.16 | 0.11 |
| unsmoothed (h0) | 0.84 | 0.55 | -0.02 | 0.27 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.05 | -0.31 | 0.05 | 0.01 | -0.02 | -0.18 | -0.22 | 0.07 | 0.09 | 0.15 | 0.17 | 0.35 | 0.16 | -0.10 | 0.27 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | 0.84 | -0.90% | 2.41% | 19.1% |
| 2 | 0.23 | 0.99 | 0.46% | 1.30% | 10.3% |
| 5 | 0.42 | 1.04 | 0.82% | 0.93% | 7.4% |
| 10 | 0.49 | 1.01 | 0.91% | 0.72% | 5.7% |
| 20 | 0.42 | 0.86 | 0.77% | 0.55% | 4.4% |
| 40 | 0.29 | 0.66 | 0.52% | 0.43% | 3.5% |
| 60 | 0.22 | 0.57 | 0.40% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.51 | 0.51 | 0.52 | 0.54 | 0.52 | 0.49 | 0.44 | 0.46 | 0.45 | 0.43 | 0.42 | 0.44 | 0.41 | 0.43 | 0.43 | 0.46 | 0.43 | 0.42 | 0.40 | 0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | 2.01 | 1.15 | 1.81 | -0.06 | 1.78 | 1.06 |
| 2013 | 0.47 | -0.66 | -1.50 | -0.50 | -2.68 | -0.79 | -1.46 |
| 2014 | 0.69 | 0.99 | 0.14 | 1.52 | -0.54 | 0.72 | 0.04 |
| 2015 | 0.46 | 0.77 | 0.11 | 0.36 | -1.21 | 1.07 | 0.53 |
| 2016 | 0.70 | 3.64 | 2.93 | 2.91 | 1.35 | 3.64 | 3.06 |
| 2017 | 0.46 | -0.67 | -1.46 | -0.24 | -2.10 | -0.69 | -1.31 |
| 2018 | 0.07 | 0.31 | -0.40 | -0.07 | -1.81 | 0.38 | -0.17 |
| 2019 | 0.64 | 2.21 | 1.45 | 1.70 | 0.05 | 1.77 | 1.16 |
| 2020 | 0.55 | 1.42 | 1.07 | 1.12 | 0.53 | 1.45 | 1.12 |
| 2021 | 0.52 | 0.60 | 0.02 | 0.52 | -0.99 | 0.62 | 0.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.04

- Top 1% of name-days: -18% of the gross P&L (14% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.15 (return a year 2.13% against 2.00%).
- Against the market: long side 1.44% a year (Sharpe 0.57), short side 0.56% (Sharpe 0.27; positive = its names lagged the market); long share 72%. Raw: long 9.31%, short -7.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.74% | 0.60 | 0.37 |
| mid | 43% | 0.86% | 0.78 | 0.33 |
| high | 20% | 0.40% | 0.42 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OAS@2010-06-17 | OAS | -0.056% | -2.8% | 1875 |
| BLUE@2013-06-19 | BLUE | 0.054% | 2.7% | 1690 |
| RRC@2004-01-02 | RRC | 0.040% | 2.0% | 2330 |
| MNK@2013-07-01 | MNK | -0.040% | -2.0% | 1122 |
| MTDR@2012-02-02 | MTDR | -0.039% | -2.0% | 1812 |
| NFLX@2004-01-02 | NFLX | -0.039% | -1.9% | 2517 |
| CLB@2004-01-02 | CLB | 0.038% | 1.9% | 2517 |
| ASPS@2009-08-10 | ASPS | 0.038% | 1.9% | 2042 |
| APA@2004-01-02 | APA | 0.038% | 1.9% | 2496 |
| AVII@2004-01-02 | SRPT | 0.035% | 1.7% | 2150 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00128 | 230.9% | -0.2954% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00107 | 193.5% | -0.2075% | -1.0% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00232 | 88.3% | 0.2051% | 1.0% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00278 | 70.5% | 0.1959% | 1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00140 | 130.4% | 0.1830% | 0.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00102 | 172.2% | -0.1758% | -0.9% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00194 | -81.4% | -0.1578% | -0.8% | yes |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00135 | 114.4% | 0.1540% | 0.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00125 | 120.1% | -0.1503% | -0.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00099 | 146.0% | -0.1451% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.84

- Top 1% of name-days: 12% of the gross P&L (14% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 1.88% against 1.75%).
- Against the market: long side 1.51% a year (Sharpe 0.55), short side 0.24% (Sharpe 0.11; positive = its names lagged the market); long share 86%. Raw: long 9.40%, short -7.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.34% | 0.28 | 0.37 |
| mid | 49% | 0.86% | 0.80 | 0.33 |
| high | 32% | 0.56% | 0.56 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | -0.050% | -2.8% | 1122 |
| OAS@2010-06-17 | OAS | -0.048% | -2.7% | 1875 |
| MTDR@2012-02-02 | MTDR | -0.042% | -2.4% | 1812 |
| APA@2004-01-02 | APA | 0.041% | 2.4% | 2496 |
| CLVS@2011-11-16 | CLVS | 0.037% | 2.1% | 1731 |
| RRC@2004-01-02 | RRC | 0.036% | 2.1% | 2330 |
| AVII@2004-01-02 | SRPT | 0.035% | 2.0% | 2149 |
| AMHC@2004-01-02 | TVTY | -0.035% | -2.0% | 2517 |
| PETD@2004-01-02 | PDCE | -0.034% | -1.9% | 2517 |
| UAUA@2006-02-02 | UAL | 0.033% | 1.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00101 | 230.9% | -0.2336% | -1.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00172 | 130.4% | 0.2248% | 1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00100 | 193.5% | -0.1944% | -1.1% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00212 | 88.3% | 0.1872% | 1.1% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00181 | 92.4% | 0.1673% | 1.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00099 | 168.1% | 0.1667% | 1.0% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00235 | 70.5% | 0.1657% | 0.9% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00195 | 83.0% | 0.1619% | 0.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00139 | 114.4% | 0.1593% | 0.9% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00184 | -81.4% | -0.1502% | -0.9% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.60 | 0.48 |

## Trials

Trials in this window, every evaluation counted: **28,912**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
