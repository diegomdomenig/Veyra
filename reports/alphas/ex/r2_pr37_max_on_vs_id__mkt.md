# r2_pr37_max_on_vs_id__mkt

As the main one on market-adjusted pieces (minus the member mean each day).

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.20 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.69 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 18% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.62 |
| IC t-stat (Newey-West, 10 lags) | 1.75 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.39 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.99 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 10.0% |
| cost-model cost a year | 3.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / 0.52% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.33 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.55 | 0.31 |
| residual Sharpe after momentum and reversal | 0.20 | -0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.36 |
| rank IC x 100 | 0.19 | 0.11 |
| IC t-stat | 1.75 | 0.80 |
| P&L t-stat, gross, unsmoothed | 1.39 | 0.92 |
| Sharpe, gross, best-net half-life | 0.61 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | -0.12 |
| best-net half-life | 5 | 10 |
| style R² | 0.37 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.61 | **0.20** | -0.02 | 0.36 | 0.37 |
| unsmoothed (h0) | 0.55 | -0.01 | 0.00 | 0.47 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.21 | -0.06 | -0.10 | 0.09 | 0.21 | -0.09 | -0.47 | 0.00 | -0.25 | 0.12 | 0.20 | 0.18 | 0.18 | -0.00 | 0.37 | -0.99 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.71 | 0.55 | -1.78% | 2.91% | 23.1% |
| 2 | -0.23 | 0.61 | -0.51% | 1.62% | 12.9% |
| 5 | -0.12 | 0.61 | -0.25% | 1.26% | 10.0% |
| 10 | -0.15 | 0.49 | -0.30% | 1.05% | 8.3% |
| 20 | -0.26 | 0.25 | -0.57% | 0.87% | 6.9% |
| 40 | -0.41 | 0.00 | -0.96% | 0.71% | 5.6% |
| 60 | -0.48 | -0.13 | -1.21% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.16 | 0.17 | 0.18 | 0.21 | 0.17 | 0.14 | 0.14 | 0.13 | 0.13 | 0.14 | 0.07 | 0.04 | 0.02 | 0.00 | 0.01 | -0.01 | -0.01 | -0.03 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 1.81 | 0.31 | 1.79 | -0.73 | 2.12 | 0.93 |
| 2013 | 0.26 | 0.11 | -1.61 | 0.43 | -2.52 | -0.07 | -1.40 |
| 2014 | 0.42 | 0.57 | -0.84 | 0.51 | -1.73 | 0.20 | -1.01 |
| 2015 | -0.14 | 0.16 | -1.07 | -0.10 | -2.17 | 0.19 | -0.79 |
| 2016 | 0.40 | 0.64 | -0.54 | 0.56 | -1.40 | 0.57 | -0.36 |
| 2017 | 0.46 | 0.20 | -1.24 | 0.39 | -1.98 | -0.01 | -1.15 |
| 2018 | -0.55 | -1.93 | -3.22 | -1.85 | -4.05 | -1.69 | -2.68 |
| 2019 | 0.52 | 1.72 | 0.56 | 1.11 | -0.92 | 1.52 | 0.59 |
| 2020 | 0.18 | 1.18 | 0.80 | 1.28 | 0.74 | 1.18 | 0.84 |
| 2021 | -0.02 | 1.10 | 0.34 | 0.73 | -0.48 | 1.32 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.61

- Top 1% of name-days: 18% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.52% against 1.36%).
- Against the market: long side 0.80% a year (Sharpe 0.70), short side 0.58% (Sharpe 0.48; positive = its names lagged the market); long share 58%. Raw: long 8.66%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.41% | 0.44 | 0.34 |
| mid | 47% | 0.64% | 0.65 | 0.34 |
| high | 23% | 0.31% | 0.29 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.038% | -2.8% | 2014 |
| TGI@2004-01-02 | TGI | 0.036% | 2.7% | 2517 |
| OSTK@2004-01-02 | OSTK | -0.030% | -2.2% | 2181 |
| LXU@2004-01-02 | LXU | -0.029% | -2.2% | 1592 |
| MNK@2013-07-01 | MNK | -0.028% | -2.1% | 1302 |
| ECYT@2011-02-04 |  | 0.028% | 2.0% | 985 |
| PTCT@2013-06-20 | PTCT | 0.028% | 2.0% | 1826 |
| DAN@2008-02-01 | DAN | 0.027% | 2.0% | 2517 |
| SRNE@2013-10-25 | SRNE | 0.025% | 1.9% | 885 |
| ECPG@2004-01-02 | ECPG | 0.025% | 1.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00081 | 281.1% | -0.2281% | -1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00091 | 230.9% | -0.2094% | -1.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00069 | 295.4% | -0.2027% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00087 | 193.5% | -0.1692% | -1.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00089 | 172.2% | -0.1532% | -1.1% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.00224 | 60.8% | -0.1365% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00079 | 171.6% | 0.1357% | 1.0% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00193 | 65.2% | -0.1258% | -0.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00133 | 87.7% | -0.1164% | -0.9% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00204 | 55.7% | -0.1133% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.55

- Top 1% of name-days: 20% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.55% against 1.38%).
- Against the market: long side 0.75% a year (Sharpe 0.59), short side 0.64% (Sharpe 0.48; positive = its names lagged the market); long share 54%. Raw: long 8.61%, short -7.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.29% | 0.29 | 0.34 |
| mid | 56% | 0.77% | 0.71 | 0.34 |
| high | 24% | 0.33% | 0.29 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.040% | -2.9% | 2014 |
| GLNG@2004-01-02 | GLNG | 0.032% | 2.3% | 2517 |
| TGI@2004-01-02 | TGI | 0.030% | 2.2% | 2517 |
| OSTK@2004-01-02 | OSTK | -0.028% | -2.0% | 2181 |
| MNK@2013-07-01 | MNK | -0.028% | -2.0% | 1302 |
| MGNX@2013-10-10 | MGNX | -0.028% | -2.0% | 1742 |
| LXU@2004-01-02 | LXU | -0.027% | -1.9% | 1592 |
| MNTA@2004-06-22 |  | 0.026% | 1.9% | 2215 |
| SRNE@2013-10-25 | SRNE | 0.025% | 1.8% | 885 |
| DAN@2008-02-01 | DAN | 0.025% | 1.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00088 | 281.1% | -0.2460% | -1.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00068 | 295.4% | -0.2023% | -1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00086 | 230.9% | -0.1986% | -1.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00098 | 172.2% | -0.1691% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00085 | 193.5% | -0.1649% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00068 | 171.6% | 0.1174% | 0.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00123 | 95.2% | -0.1173% | -0.9% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00137 | -85.4% | 0.1167% | 0.8% | yes |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00207 | 55.7% | -0.1155% | -0.8% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00130 | 87.7% | -0.1139% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.21 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **18,468**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
