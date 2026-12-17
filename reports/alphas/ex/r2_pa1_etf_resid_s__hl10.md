# r2_pa1_etf_resid_s__hl10

PA1 with the half-life capped at 10 sessions (b).

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.20** |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.93 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.26 / 1.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 58% / 12% / -3% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.61 |
| IC t-stat (Newey-West, 10 lags) | 1.64 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.26 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.06 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | 0.60% |
| daily turnover | 7.2% |
| cost-model cost a year | 2.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.95% / 0.81% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.20 | 0.99 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | 0.95 | 0.78 |
| residual Sharpe after momentum and reversal | 0.93 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 1.26 | 1.07 |
| rank IC x 100 | 0.17 | 0.22 |
| IC t-stat | 1.64 | 1.88 |
| P&L t-stat, gross, unsmoothed | 2.26 | 2.08 |
| Sharpe, gross, best-net half-life | 1.06 | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.39 |
| best-net half-life | 20 | 20 |
| style R² | 0.20 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.20 | **0.93** | 0.01 | 0.26 | 0.30 |
| unsmoothed (h0) | 0.95 | 0.53 | 0.05 | 0.45 | 0.58 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.27 | 0.04 | -0.08 | 0.02 | 0.16 | -0.09 | -0.34 | 0.04 | -0.18 | 0.02 | 0.14 | 0.10 | 0.04 | -0.00 | 0.20 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.37 | 0.95 | -3.06% | 4.93% | 39.1% |
| 2 | 0.00 | 1.14 | 0.00% | 2.07% | 16.5% |
| 5 | 0.27 | 1.20 | 0.49% | 1.44% | 11.4% |
| 10 | 0.36 | 1.17 | 0.61% | 1.14% | 9.1% |
| 20 | 0.36 | 1.06 | 0.60% | 0.91% | 7.2% |
| 40 | 0.25 | 0.83 | 0.41% | 0.73% | 5.8% |
| 60 | 0.18 | 0.70 | 0.32% | 0.67% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.16 | 0.20 | 0.17 | 0.21 | 0.20 | 0.17 | 0.13 | 0.08 | 0.11 | 0.10 | 0.09 | 0.08 | 0.05 | 0.09 | 0.10 | 0.09 | 0.05 | 0.06 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 2.29 | 0.87 | 1.99 | -2.67 | 2.85 | 1.90 |
| 2013 | -0.03 | -0.96 | -2.60 | -0.12 | -5.10 | -0.35 | -1.42 |
| 2014 | 0.26 | -0.20 | -1.39 | -0.77 | -4.21 | -0.74 | -1.48 |
| 2015 | 0.19 | 0.32 | -0.89 | 1.29 | -2.22 | -0.24 | -0.97 |
| 2016 | 0.39 | 2.52 | 1.35 | 1.82 | -1.54 | 2.83 | 1.92 |
| 2017 | 0.09 | 0.81 | -0.64 | -0.19 | -4.33 | 0.87 | -0.09 |
| 2018 | 0.07 | 0.95 | -0.31 | 1.58 | -2.02 | -0.50 | -1.38 |
| 2019 | -0.24 | 1.07 | -0.11 | -0.37 | -3.93 | 1.48 | 0.69 |
| 2020 | 0.36 | 2.03 | 1.57 | 2.00 | 0.98 | 2.20 | 1.78 |
| 2021 | 0.31 | 2.17 | 1.39 | 1.30 | -0.66 | 1.59 | 0.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.20

- Top 1% of name-days: 58% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.26 (return a year 2.27% against 2.18%).
- Against the market: long side 1.14% a year (Sharpe 1.20), short side 1.04% (Sharpe 1.04; positive = its names lagged the market); long share 52%. Raw: long 8.99%, short -6.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.75% | 0.87 | 0.33 |
| mid | 37% | 0.81% | 0.95 | 0.33 |
| high | 28% | 0.62% | 0.63 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.051% | -2.3% | 1720 |
| PTCT@2013-06-20 | PTCT | 0.033% | 1.5% | 1651 |
| KMRT@2004-01-02 | SHLD | -0.027% | -1.2% | 1184 |
| FOSL@2004-01-02 | FOSL | -0.027% | -1.2% | 1756 |
| MRTX@2013-07-15 | MRTX | -0.026% | -1.2% | 982 |
| HRTX@2014-01-23 | HRTX | 0.026% | 1.2% | 1554 |
| UNXLD@2010-12-10 | UNXL | -0.025% | -1.1% | 335 |
| PANL@2004-01-02 | OLED | -0.023% | -1.1% | 2223 |
| VPRT@2005-09-30 | CMPR | 0.023% | 1.1% | 2268 |
| UCO@2004-01-02 | AROC | 0.023% | 1.0% | 1795 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00128 | 281.1% | -0.3610% | -1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00121 | 193.5% | -0.2342% | -1.1% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00080 | 229.0% | -0.1826% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00103 | 171.6% | 0.1768% | 0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00104 | 151.2% | -0.1568% | -0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00120 | 130.4% | 0.1562% | 0.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00137 | 109.7% | 0.1503% | 0.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00101 | 146.0% | -0.1476% | -0.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00109 | 112.2% | -0.1226% | -0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00109 | 108.0% | -0.1176% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.95

- Top 1% of name-days: 46% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.04 (return a year 2.28% against 2.12%).
- Against the market: long side 1.27% a year (Sharpe 1.20), short side 0.85% (Sharpe 0.61; positive = its names lagged the market); long share 60%. Raw: long 9.12%, short -7.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.68% | 0.71 | 0.33 |
| mid | 37% | 0.79% | 0.80 | 0.33 |
| high | 30% | 0.64% | 0.62 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.046% | -2.2% | 1458 |
| HRTX@2014-01-23 | HRTX | 0.030% | 1.4% | 1374 |
| UNXLD@2010-12-10 | UNXL | -0.029% | -1.4% | 259 |
| KRYS@2017-09-20 | KRYS | 0.029% | 1.3% | 548 |
| SPB@2010-03-18 | SPB | 0.027% | 1.3% | 1922 |
| Z@2011-07-20 | Z | 0.026% | 1.2% | 1801 |
| AHC@2004-01-02 | HES | 0.026% | 1.2% | 2178 |
| ALEC@2019-02-07 | ALEC | 0.025% | 1.2% | 355 |
| GKOS@2015-06-25 | GKOS | 0.025% | 1.2% | 1029 |
| KRB@2004-01-02 | VIAC | -0.025% | -1.2% | 2079 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00125 | 281.1% | -0.3512% | -1.7% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00087 | 229.0% | -0.1984% | -0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00101 | 193.5% | -0.1951% | -0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00110 | 171.6% | 0.1882% | 0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00109 | 151.2% | -0.1648% | -0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00126 | 130.4% | 0.1644% | 0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00133 | 121.7% | 0.1613% | 0.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00134 | 108.0% | -0.1450% | -0.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00129 | 112.2% | -0.1443% | -0.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00130 | 109.7% | 0.1421% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.11 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **1,444**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
