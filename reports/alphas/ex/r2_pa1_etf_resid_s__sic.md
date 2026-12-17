# r2_pa1_etf_resid_s__sic

PA1 with SPY plus a sector SPDR from a fixed SIC map instead of the best fit (c).

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.09** |
| Sharpe, gross, unsmoothed | 0.97 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.79 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.14 / 1.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 12% / 4% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 1.83 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 1.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.32 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.04 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | -0.20 |
| annual return, net of 5 bps | 0.88% |
| daily turnover | 8.6% |
| cost-model cost a year | 2.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.52% / 0.71% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.09 | 0.70 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.97 | 0.66 |
| residual Sharpe after momentum and reversal | 0.79 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 1.14 | 0.75 |
| rank IC x 100 | 0.22 | 0.23 |
| IC t-stat | 1.83 | 1.64 |
| P&L t-stat, gross, unsmoothed | 2.32 | 1.82 |
| Sharpe, gross, best-net half-life | 1.04 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.29 |
| best-net half-life | 10 | 40 |
| style R² | 0.28 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.09 | **0.79** | 0.01 | 0.33 | 0.32 |
| unsmoothed (h0) | 0.97 | 0.56 | 0.06 | 0.57 | 0.61 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.29 | 0.04 | -0.10 | 0.03 | 0.20 | -0.01 | -0.44 | 0.09 | -0.16 | 0.02 | 0.14 | 0.07 | 0.02 | 0.03 | 0.28 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.50 | 0.97 | -1.38% | 3.81% | 30.2% |
| 2 | 0.22 | 1.07 | 0.54% | 1.81% | 14.4% |
| 5 | 0.38 | 1.09 | 0.85% | 1.31% | 10.4% |
| 10 | 0.41 | 1.04 | 0.88% | 1.09% | 8.6% |
| 20 | 0.39 | 0.94 | 0.83% | 0.94% | 7.4% |
| 40 | 0.32 | 0.80 | 0.71% | 0.83% | 6.6% |
| 60 | 0.24 | 0.68 | 0.57% | 0.77% | 6.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.23 | 0.22 | 0.20 | 0.20 | 0.21 | 0.17 | 0.15 | 0.13 | 0.15 | 0.15 | 0.15 | 0.15 | 0.12 | 0.17 | 0.17 | 0.15 | 0.12 | 0.09 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 1.90 | 0.68 | 1.45 | -1.91 | 2.23 | 1.26 |
| 2013 | 0.08 | -0.45 | -1.86 | 0.42 | -3.17 | -0.54 | -1.71 |
| 2014 | 0.23 | -0.65 | -1.61 | -0.60 | -2.99 | -1.05 | -1.82 |
| 2015 | 0.12 | -0.16 | -1.10 | 0.71 | -1.76 | -0.44 | -1.21 |
| 2016 | 0.30 | 1.22 | 0.37 | 0.74 | -1.49 | 1.46 | 0.72 |
| 2017 | 0.20 | 0.87 | -0.34 | 0.28 | -2.79 | 1.04 | 0.02 |
| 2018 | 0.10 | 1.03 | -0.01 | 1.54 | -1.06 | 0.68 | -0.21 |
| 2019 | -0.10 | 1.57 | 0.67 | -0.21 | -2.59 | 1.90 | 1.12 |
| 2020 | 0.63 | 2.20 | 1.86 | 2.25 | 1.62 | 2.19 | 1.87 |
| 2021 | 0.42 | 2.00 | 1.36 | 1.65 | 0.27 | 1.70 | 1.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.09

- Top 1% of name-days: 63% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.14 (return a year 2.48% against 2.42%).
- Against the market: long side 1.60% a year (Sharpe 1.39), short side 0.82% (Sharpe 0.65; positive = its names lagged the market); long share 66%. Raw: long 9.44%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.75% | 0.81 | 0.31 |
| mid | 39% | 0.94% | 0.97 | 0.34 |
| high | 30% | 0.72% | 0.58 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.041% | -1.7% | 2014 |
| ASPS@2009-08-10 | ASPS | 0.031% | 1.3% | 1703 |
| TGI@2004-01-02 | TGI | 0.030% | 1.2% | 2517 |
| GKOS@2015-06-25 | GKOS | 0.029% | 1.2% | 1331 |
| WLL@2004-01-02 | WLL | -0.028% | -1.2% | 2071 |
| PTCT@2013-06-20 | PTCT | 0.027% | 1.1% | 1800 |
| HRTX@2014-01-23 | HRTX | 0.026% | 1.1% | 1616 |
| VPRT@2005-09-30 | CMPR | 0.026% | 1.1% | 2517 |
| TRUP@2014-07-18 | TRUP | -0.025% | -1.0% | 940 |
| INSM@2004-01-02 | INSM | 0.024% | 1.0% | 2055 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00123 | 281.1% | -0.3463% | -1.4% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00099 | 229.0% | -0.2270% | -0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00115 | 193.5% | -0.2231% | -0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00102 | 170.8% | 0.1749% | 0.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00111 | 151.2% | -0.1675% | -0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00121 | 130.4% | 0.1582% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00092 | 171.6% | 0.1573% | 0.7% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00178 | 85.8% | -0.1530% | -0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00098 | 140.1% | 0.1376% | 0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00116 | 108.0% | -0.1258% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.97

- Top 1% of name-days: 55% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 2.76% against 2.68%).
- Against the market: long side 1.84% a year (Sharpe 1.35), short side 0.84% (Sharpe 0.53; positive = its names lagged the market); long share 69%. Raw: long 9.69%, short -7.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.78% | 0.78 | 0.31 |
| mid | 39% | 1.05% | 0.89 | 0.34 |
| high | 31% | 0.84% | 0.64 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.039% | -1.5% | 1951 |
| INSM@2004-01-02 | INSM | 0.035% | 1.3% | 2035 |
| TEX@2004-01-02 | TEX | 0.032% | 1.2% | 2514 |
| GBX@2004-01-02 | GBX | 0.030% | 1.1% | 2513 |
| LL@2007-11-09 | LL | 0.029% | 1.1% | 2009 |
| WLL@2004-01-02 | WLL | -0.029% | -1.1% | 2004 |
| HRTX@2014-01-23 | HRTX | 0.028% | 1.0% | 1616 |
| VECO@2004-01-02 | VECO | 0.027% | 1.0% | 2507 |
| ASPS@2009-08-10 | ASPS | 0.026% | 1.0% | 1639 |
| TGI@2004-01-02 | TGI | 0.026% | 1.0% | 2486 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00111 | 281.1% | -0.3122% | -1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00116 | 170.8% | 0.1978% | 0.7% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00085 | 229.0% | -0.1941% | -0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00089 | 193.5% | -0.1723% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00086 | 171.6% | 0.1483% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00112 | 130.4% | 0.1467% | 0.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00094 | 151.2% | -0.1416% | -0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00122 | 108.0% | -0.1319% | -0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00078 | 168.1% | -0.1319% | -0.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00103 | 121.7% | 0.1258% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.12 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **1,290**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
