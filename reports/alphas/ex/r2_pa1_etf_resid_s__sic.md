# r2_pa1_etf_resid_s__sic

PA1 with SPY plus a sector SPDR from a fixed SIC map instead of the best fit (c).

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.08** |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.76 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.13 / 1.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 1.91 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 1.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.30 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.04 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | 0.88% |
| daily turnover | 8.6% |
| cost-model cost a year | 2.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.42% / 0.81% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.08 | 0.71 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.96 | 0.67 |
| residual Sharpe after momentum and reversal | 0.76 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 1.13 | 0.75 |
| rank IC x 100 | 0.23 | 0.24 |
| IC t-stat | 1.91 | 1.71 |
| P&L t-stat, gross, unsmoothed | 2.30 | 1.81 |
| Sharpe, gross, best-net half-life | 1.04 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.30 |
| best-net half-life | 10 | 20 |
| style R² | 0.29 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.08 | **0.76** | 0.01 | 0.33 | 0.31 |
| unsmoothed (h0) | 0.96 | 0.52 | 0.06 | 0.57 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.29 | 0.04 | -0.09 | 0.03 | 0.22 | -0.00 | -0.44 | 0.10 | -0.18 | 0.02 | 0.15 | 0.08 | 0.09 | 0.03 | 0.29 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.50 | 0.96 | -1.38% | 3.81% | 30.2% |
| 2 | 0.22 | 1.06 | 0.53% | 1.81% | 14.4% |
| 5 | 0.38 | 1.08 | 0.84% | 1.31% | 10.4% |
| 10 | 0.41 | 1.04 | 0.88% | 1.09% | 8.6% |
| 20 | 0.39 | 0.95 | 0.84% | 0.94% | 7.4% |
| 40 | 0.32 | 0.80 | 0.71% | 0.83% | 6.6% |
| 60 | 0.27 | 0.71 | 0.64% | 0.77% | 6.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.24 | 0.23 | 0.20 | 0.19 | 0.19 | 0.17 | 0.15 | 0.13 | 0.16 | 0.16 | 0.16 | 0.16 | 0.13 | 0.17 | 0.17 | 0.15 | 0.12 | 0.09 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 2.06 | 0.86 | 1.78 | -1.54 | 2.23 | 1.28 |
| 2013 | 0.05 | -0.55 | -1.97 | 0.14 | -3.50 | -0.56 | -1.75 |
| 2014 | 0.25 | -0.58 | -1.56 | -0.59 | -3.02 | -0.89 | -1.68 |
| 2015 | 0.15 | -0.01 | -0.96 | 0.83 | -1.67 | -0.35 | -1.12 |
| 2016 | 0.32 | 1.26 | 0.42 | 0.74 | -1.44 | 1.52 | 0.78 |
| 2017 | 0.18 | 0.66 | -0.54 | 0.06 | -3.01 | 0.82 | -0.19 |
| 2018 | 0.12 | 0.95 | -0.10 | 1.48 | -1.14 | 0.66 | -0.24 |
| 2019 | -0.13 | 1.53 | 0.63 | -0.12 | -2.47 | 1.78 | 1.00 |
| 2020 | 0.65 | 2.14 | 1.81 | 2.26 | 1.63 | 2.12 | 1.80 |
| 2021 | 0.43 | 1.99 | 1.36 | 1.58 | 0.20 | 1.77 | 1.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.08

- Top 1% of name-days: 61% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.13 (return a year 2.46% against 2.40%).
- Against the market: long side 1.51% a year (Sharpe 1.32), short side 0.90% (Sharpe 0.72; positive = its names lagged the market); long share 63%. Raw: long 9.38%, short -6.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.71% | 0.76 | 0.33 |
| mid | 39% | 0.94% | 0.97 | 0.33 |
| high | 31% | 0.75% | 0.62 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.040% | -1.7% | 2014 |
| ASPS@2009-08-10 | ASPS | 0.030% | 1.2% | 2169 |
| TGI@2004-01-02 | TGI | 0.029% | 1.2% | 2517 |
| GKOS@2015-06-25 | GKOS | 0.028% | 1.2% | 1331 |
| WLL@2004-01-02 | WLL | -0.028% | -1.1% | 2050 |
| PTCT@2013-06-20 | PTCT | 0.027% | 1.1% | 1800 |
| HRTX@2014-01-23 | HRTX | 0.026% | 1.1% | 1616 |
| UNXLD@2010-12-10 | UNXL | -0.025% | -1.0% | 405 |
| PBYI@2012-10-19 | PBYI | 0.025% | 1.0% | 1905 |
| TRUP@2014-07-18 | TRUP | -0.025% | -1.0% | 940 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00120 | 281.1% | -0.3362% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00112 | 193.5% | -0.2160% | -0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00091 | 171.6% | 0.1557% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00119 | 130.4% | 0.1553% | 0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00101 | 151.2% | -0.1526% | -0.6% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00175 | 85.8% | -0.1504% | -0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00088 | 170.8% | 0.1501% | 0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00093 | 140.1% | 0.1297% | 0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00113 | 108.0% | -0.1217% | -0.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00102 | 98.0% | 0.0997% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.96

- Top 1% of name-days: 52% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 2.76% against 2.68%).
- Against the market: long side 1.74% a year (Sharpe 1.28), short side 0.95% (Sharpe 0.60; positive = its names lagged the market); long share 65%. Raw: long 9.61%, short -6.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.77% | 0.75 | 0.33 |
| mid | 39% | 1.05% | 0.89 | 0.33 |
| high | 32% | 0.86% | 0.66 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.037% | -1.4% | 1951 |
| INSM@2004-01-02 | INSM | 0.034% | 1.3% | 2036 |
| TEX@2004-01-02 | TEX | 0.031% | 1.1% | 2514 |
| GBX@2004-01-02 | GBX | 0.029% | 1.1% | 2513 |
| LL@2007-11-09 | LL | 0.029% | 1.1% | 2010 |
| WLL@2004-01-02 | WLL | -0.028% | -1.0% | 1982 |
| PBYI@2012-10-19 | PBYI | 0.027% | 1.0% | 1859 |
| HRTX@2014-01-23 | HRTX | 0.027% | 1.0% | 1616 |
| VECO@2004-01-02 | VECO | 0.027% | 1.0% | 2507 |
| TGI@2004-01-02 | TGI | 0.026% | 1.0% | 2486 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00106 | 281.1% | -0.2992% | -1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00103 | 170.8% | 0.1760% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00085 | 193.5% | -0.1638% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00085 | 171.6% | 0.1455% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00109 | 130.4% | 0.1425% | 0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00081 | 168.1% | -0.1354% | -0.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00085 | 151.2% | -0.1284% | -0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00118 | 108.0% | -0.1277% | -0.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00103 | 121.7% | 0.1256% | 0.5% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00141 | 85.8% | -0.1213% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.12 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **7,646**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
