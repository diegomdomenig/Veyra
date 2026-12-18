# r2_pm42_signed_volume_co__raw_inv

Plain monthly sign, quiet months weigh more (weights 1 / dv).

Family PM, catalogue idea PM42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.17 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.48 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -115% / 14% / 3% |
| rank IC (1 session ahead), mean | 0.0073 |
| IC information ratio, annualised | 1.63 |
| IC t-stat (Newey-West, 10 lags) | 5.35 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0073 / 5.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.94 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | 0.08 |
| annual return, net of 5 bps | 0.93% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / 0.67% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.34 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.28 | 0.20 |
| residual Sharpe after momentum and reversal | 0.17 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.44 |
| rank IC x 100 | 0.73 | 0.97 |
| IC t-stat | 5.35 | 5.35 |
| P&L t-stat, gross, unsmoothed | 0.94 | 0.61 |
| Sharpe, gross, best-net half-life | 0.42 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.84 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.42 | **0.17** | 0.74 | 0.01 | 0.84 |
| unsmoothed (h0) | 0.28 | -0.16 | 0.59 | 0.01 | 0.82 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.12 | 0.10 | 0.04 | -0.03 | -0.07 | 0.87 | -0.03 | 0.47 | 0.15 | -0.37 | -0.37 | -0.23 | -0.27 | 0.29 | 0.84 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.51 | 0.28 | -7.36% | 7.95% | 63.1% |
| 2 | -0.58 | 0.32 | -1.99% | 2.82% | 22.4% |
| 5 | -0.12 | 0.36 | -0.42% | 1.46% | 11.6% |
| 10 | 0.08 | 0.39 | 0.30% | 0.86% | 6.9% |
| 20 | 0.18 | 0.40 | 0.65% | 0.55% | 4.4% |
| 40 | 0.22 | 0.40 | 0.81% | 0.41% | 3.3% |
| 60 | 0.25 | 0.42 | 0.93% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.73 | 0.74 | 0.74 | 0.74 | 0.72 | 0.68 | 0.70 | 0.66 | 0.74 | 0.76 | 0.76 | 0.77 | 0.78 | 0.80 | 0.74 | 0.72 | 0.72 | 0.68 | 0.74 | 0.75 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 0.20 | -0.03 | -0.56 | -4.45 | 0.20 | -0.03 |
| 2013 | 0.59 | 0.54 | 0.29 | 0.68 | -3.33 | 0.54 | 0.29 |
| 2014 | 0.55 | -0.32 | -0.59 | -0.17 | -4.61 | -0.32 | -0.59 |
| 2015 | 1.45 | 1.48 | 1.33 | 1.01 | -1.35 | 1.48 | 1.33 |
| 2016 | 0.04 | -1.25 | -1.42 | -0.64 | -3.98 | -1.25 | -1.42 |
| 2017 | 0.96 | 1.21 | 1.02 | 1.09 | -2.01 | 1.21 | 1.02 |
| 2018 | 0.82 | 1.01 | 0.82 | 0.75 | -2.20 | 1.01 | 0.82 |
| 2019 | 0.50 | -0.06 | -0.22 | -0.01 | -2.77 | -0.06 | -0.22 |
| 2020 | 0.82 | 0.52 | 0.39 | -0.09 | -1.92 | 0.52 | 0.39 |
| 2021 | 1.23 | 0.78 | 0.63 | 0.68 | -1.63 | 0.78 | 0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.42

- Top 1% of name-days: -115% of the gross P&L (14% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 1.74% against 1.55%).
- Against the market: long side 0.86% a year (Sharpe 0.41), short side 0.67% (Sharpe 0.37; positive = its names lagged the market); long share 56%. Raw: long 8.73%, short -7.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.46% | 0.38 | 0.33 |
| mid | 59% | 0.92% | 0.60 | 0.34 |
| high | 11% | 0.17% | 0.10 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.056% | -3.6% | 985 |
| GME@2004-01-02 | GME | -0.055% | -3.5% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.050% | -3.2% | 2014 |
| STRP@2013-08-01 |  | 0.044% | 2.8% | 565 |
| PCYC@2004-01-02 |  | 0.043% | 2.8% | 857 |
| MARA@2014-07-28 | MARA | -0.043% | -2.8% | 251 |
| FLGT@2016-09-29 | FLGT | 0.043% | 2.8% | 442 |
| ENPH@2012-03-30 | ENPH | 0.043% | 2.8% | 989 |
| SDRL@2010-04-15 | SDRL | 0.037% | 2.4% | 1151 |
| SHOP@2015-05-21 | SHOP | 0.036% | 2.3% | 1407 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00159 | 281.1% | -0.4475% | -2.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00115 | 230.9% | -0.2664% | -1.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00069 | 295.4% | -0.2030% | -1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00139 | 145.0% | 0.2015% | 1.3% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00231 | 73.9% | 0.1706% | 1.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00173 | 97.6% | -0.1685% | -1.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00139 | 110.5% | 0.1534% | 1.0% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00129 | 109.7% | -0.1417% | -0.9% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00163 | 86.9% | 0.1414% | 0.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00122 | 108.0% | 0.1321% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.28

- Top 1% of name-days: -210% of the gross P&L (13% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.94% against 0.83%).
- Against the market: long side 0.53% a year (Sharpe 0.35), short side 0.29% (Sharpe 0.19; positive = its names lagged the market); long share 65%. Raw: long 8.40%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.14% | 0.13 | 0.33 |
| mid | 86% | 0.72% | 0.57 | 0.34 |
| high | -3% | -0.02% | -0.02 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.046% | -5.6% | 1951 |
| OMER@2009-10-08 | OMER | -0.038% | -4.6% | 1742 |
| STMP@2004-01-02 |  | 0.036% | 4.4% | 2475 |
| MBI@2004-01-02 | MBI | -0.031% | -3.7% | 2517 |
| MARA@2014-07-28 | MARA | -0.030% | -3.7% | 251 |
| STRP@2013-08-01 |  | 0.030% | 3.6% | 565 |
| CLVS@2011-11-16 | CLVS | 0.029% | 3.5% | 1913 |
| MGNX@2013-10-10 | MGNX | -0.029% | -3.5% | 1742 |
| NVAX@2004-01-02 | NVAX | -0.029% | -3.5% | 985 |
| NVCR@2015-10-02 | NVCR | 0.029% | 3.4% | 1113 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00126 | 295.4% | -0.3715% | -4.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00148 | 145.0% | 0.2150% | 2.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00124 | 168.1% | -0.2083% | -2.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00075 | 230.9% | -0.1740% | -2.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00128 | 130.0% | -0.1661% | -2.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00078 | 193.5% | 0.1513% | 1.8% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00141 | 103.9% | 0.1460% | 1.8% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00153 | -89.9% | 0.1371% | 1.6% | yes |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00143 | 95.1% | -0.1355% | -1.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00048 | 281.1% | -0.1347% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.55 | 0.83 | 0.87 |

## Trials

Trials in this window, every evaluation counted: **38,012**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
