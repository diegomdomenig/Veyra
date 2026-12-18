# r2_pa7_resid_on_id_split__blend

Equal blend of the finished __tri_1530 and __1530_gap scores (the kernel and the five-session form to 15:30).

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.42** |
| Sharpe, gross, unsmoothed | 1.39 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.26 / 1.24 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.48 / 1.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 58% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.23 |
| IC t-stat (Newey-West, 10 lags) | 2.99 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 2.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.34 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.59 |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 1.62% |
| daily turnover | 11.6% |
| cost-model cost a year | 3.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.83% / 1.50% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.42 | 1.09 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 1.39 | 1.09 |
| residual Sharpe after momentum and reversal | 1.26 | 0.91 |
| Sharpe, gross, returns clipped at ±30% | 1.48 | 1.15 |
| rank IC x 100 | 0.38 | 0.38 |
| IC t-stat | 2.99 | 2.83 |
| P&L t-stat, gross, unsmoothed | 3.34 | 2.84 |
| Sharpe, gross, best-net half-life | 1.35 | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.66 | 0.43 |
| best-net half-life | 10 | 10 |
| style R² | 0.54 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.42 | **1.26** | -0.00 | 0.51 | 0.55 |
| unsmoothed (h0) | 1.39 | 1.24 | 0.04 | 0.61 | 0.64 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.34 | 0.03 | -0.12 | 0.09 | 0.26 | -0.05 | -0.66 | 0.06 | -0.21 | 0.04 | 0.18 | 0.10 | 0.13 | 0.05 | 0.54 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.00 | 1.39 | -2.89% | 6.66% | 52.9% |
| 2 | 0.26 | 1.42 | 0.73% | 2.95% | 23.4% |
| 5 | 0.59 | 1.42 | 1.53% | 1.92% | 15.2% |
| 10 | 0.66 | 1.35 | 1.62% | 1.46% | 11.6% |
| 20 | 0.57 | 1.18 | 1.39% | 1.20% | 9.5% |
| 40 | 0.40 | 0.91 | 1.01% | 1.05% | 8.3% |
| 60 | 0.29 | 0.75 | 0.76% | 0.99% | 7.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.15 | 0.13 | 0.22 | 0.22 | 0.13 | 0.12 | 0.16 | 0.15 | 0.21 | 0.19 | 0.20 | 0.16 | 0.15 | 0.10 | 0.08 | 0.10 | -0.01 | -0.08 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 2.24 | 0.63 | 1.59 | -3.62 | 2.52 | 1.35 |
| 2013 | 0.24 | 1.94 | 0.00 | 1.56 | -4.56 | 1.82 | 0.35 |
| 2014 | 0.43 | 0.87 | -0.48 | 1.14 | -3.02 | 0.32 | -0.74 |
| 2015 | 0.42 | 0.94 | -0.50 | 1.68 | -2.96 | 0.29 | -0.79 |
| 2016 | 0.30 | 1.61 | 0.41 | 1.47 | -2.21 | 1.75 | 0.82 |
| 2017 | 0.73 | 1.66 | -0.10 | 2.57 | -3.06 | 1.57 | 0.21 |
| 2018 | 0.52 | 1.99 | 0.45 | 3.08 | -1.51 | 1.23 | 0.05 |
| 2019 | -0.12 | 0.55 | -0.88 | -0.21 | -4.64 | 0.89 | -0.24 |
| 2020 | 0.93 | 2.07 | 1.72 | 2.36 | 1.36 | 1.98 | 1.68 |
| 2021 | 0.29 | 2.47 | 1.70 | 1.32 | -0.69 | 2.49 | 1.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.42

- Top 1% of name-days: 58% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.48 (return a year 3.71% against 3.70%).
- Against the market: long side 2.06% a year (Sharpe 1.52), short side 1.63% (Sharpe 1.22; positive = its names lagged the market); long share 56%. Raw: long 9.94%, short -6.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 1.02% | 0.99 | 0.32 |
| mid | 39% | 1.44% | 1.35 | 0.34 |
| high | 33% | 1.23% | 1.10 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | 0.044% | 1.2% | 2517 |
| INSM@2004-01-02 | INSM | 0.043% | 1.2% | 1987 |
| GLNG@2004-01-02 | GLNG | 0.035% | 1.0% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.031% | 0.8% | 1777 |
| MXWL@2004-01-02 | MXWL | -0.030% | -0.8% | 901 |
| GME@2004-01-02 | GME | 0.030% | 0.8% | 2185 |
| X@2004-01-02 | X | -0.026% | -0.7% | 2517 |
| VIA.B@2004-01-02 | VIAC | -0.026% | -0.7% | 2517 |
| MTW@2004-01-02 | MTW | 0.026% | 0.7% | 2314 |
| TK@2004-01-02 | TK | -0.025% | -0.7% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00117 | 170.8% | 0.1999% | 0.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00168 | 103.9% | 0.1750% | 0.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00097 | 151.2% | -0.1472% | -0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00048 | 295.4% | -0.1425% | -0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00082 | 171.6% | 0.1399% | 0.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00098 | 130.0% | 0.1280% | 0.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00113 | 112.2% | -0.1271% | -0.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00105 | 119.6% | 0.1257% | 0.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00128 | 95.9% | 0.1233% | 0.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00093 | 120.1% | -0.1116% | -0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.39

- Top 1% of name-days: 45% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.46 (return a year 4.01% against 4.02%).
- Against the market: long side 2.08% a year (Sharpe 1.38), short side 1.94% (Sharpe 1.32; positive = its names lagged the market); long share 52%. Raw: long 9.97%, short -5.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 1.47% | 1.32 | 0.32 |
| mid | 38% | 1.52% | 1.20 | 0.34 |
| high | 26% | 1.03% | 0.93 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.038% | 1.0% | 1981 |
| GLNG@2004-01-02 | GLNG | 0.034% | 0.8% | 2517 |
| CWEI@2004-01-02 |  | -0.033% | -0.8% | 1336 |
| KOP@2006-02-01 | KOP | 0.030% | 0.7% | 2501 |
| SUPN@2012-05-01 | SUPN | 0.029% | 0.7% | 1588 |
| GCO@2004-01-02 | GCO | 0.028% | 0.7% | 2517 |
| GDOT@2010-07-22 | GDOT | 0.027% | 0.7% | 2517 |
| MTW@2004-01-02 | MTW | 0.026% | 0.7% | 2314 |
| WNC@2004-01-02 | WNC | 0.026% | 0.6% | 2470 |
| TGTX@2013-05-30 | TGTX | -0.024% | -0.6% | 1408 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00088 | 170.8% | 0.1501% | 0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00071 | 193.5% | 0.1366% | 0.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00130 | 103.9% | 0.1355% | 0.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00108 | 119.6% | 0.1288% | 0.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00093 | 124.5% | 0.1162% | 0.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00114 | 95.1% | -0.1085% | -0.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00088 | 121.7% | 0.1069% | 0.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00069 | 151.2% | -0.1038% | -0.3% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00091 | 109.7% | 0.1003% | 0.2% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00102 | 96.0% | -0.0975% | -0.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.31 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **22,542**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
