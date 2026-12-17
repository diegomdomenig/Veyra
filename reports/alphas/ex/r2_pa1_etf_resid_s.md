# r2_pa1_etf_resid_s

Minus the 60-session OU s-score of the residual against SPY and the best-fit sector/industry ETF (bars to t-1), half-life <= 30.

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.14** |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.86 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.19 / 1.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 1.75 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.32 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.08 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | 0.73% |
| daily turnover | 8.6% |
| cost-model cost a year | 2.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.09% / 0.98% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.14 | 0.93 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.98 | 0.84 |
| residual Sharpe after momentum and reversal | 0.86 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 1.19 | 0.98 |
| rank IC x 100 | 0.19 | 0.24 |
| IC t-stat | 1.75 | 1.96 |
| P&L t-stat, gross, unsmoothed | 2.32 | 2.19 |
| Sharpe, gross, best-net half-life | 1.08 | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.39 |
| best-net half-life | 10 | 20 |
| style R² | 0.30 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.14 | **0.86** | 0.00 | 0.31 | 0.33 |
| unsmoothed (h0) | 0.98 | 0.59 | 0.04 | 0.52 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.31 | 0.04 | -0.09 | 0.03 | 0.21 | -0.02 | -0.45 | 0.10 | -0.18 | 0.01 | 0.15 | 0.08 | 0.03 | 0.03 | 0.30 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.63 | 0.98 | -1.57% | 3.79% | 30.1% |
| 2 | 0.18 | 1.11 | 0.40% | 1.81% | 14.3% |
| 5 | 0.36 | 1.14 | 0.73% | 1.31% | 10.4% |
| 10 | 0.38 | 1.08 | 0.73% | 1.09% | 8.6% |
| 20 | 0.34 | 0.96 | 0.65% | 0.94% | 7.4% |
| 40 | 0.25 | 0.78 | 0.50% | 0.83% | 6.6% |
| 60 | 0.20 | 0.68 | 0.41% | 0.77% | 6.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.19 | 0.20 | 0.19 | 0.21 | 0.21 | 0.18 | 0.15 | 0.10 | 0.12 | 0.12 | 0.10 | 0.10 | 0.07 | 0.10 | 0.11 | 0.08 | 0.06 | 0.05 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 2.15 | 0.88 | 1.91 | -1.56 | 2.24 | 1.23 |
| 2013 | 0.03 | -1.21 | -2.70 | -0.45 | -4.35 | -1.03 | -2.28 |
| 2014 | 0.33 | -0.16 | -1.24 | -0.09 | -2.72 | -0.67 | -1.54 |
| 2015 | 0.09 | 0.13 | -0.94 | 1.17 | -1.65 | -0.33 | -1.21 |
| 2016 | 0.32 | 2.06 | 1.02 | 1.41 | -1.16 | 2.16 | 1.26 |
| 2017 | 0.18 | 1.02 | -0.31 | 0.54 | -2.84 | 1.17 | 0.05 |
| 2018 | 0.12 | 1.09 | -0.07 | 1.84 | -1.06 | 0.57 | -0.42 |
| 2019 | -0.26 | 1.22 | 0.20 | -0.49 | -3.13 | 1.47 | 0.59 |
| 2020 | 0.44 | 2.03 | 1.67 | 1.96 | 1.27 | 2.06 | 1.70 |
| 2021 | 0.41 | 2.08 | 1.39 | 1.56 | 0.05 | 1.94 | 1.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.14

- Top 1% of name-days: 51% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 2.35% against 2.29%).
- Against the market: long side 1.19% a year (Sharpe 1.16), short side 1.10% (Sharpe 1.02; positive = its names lagged the market); long share 52%. Raw: long 9.04%, short -6.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.72% | 0.82 | 0.33 |
| mid | 40% | 0.90% | 1.04 | 0.33 |
| high | 29% | 0.66% | 0.63 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.046% | -2.0% | 2006 |
| PTCT@2013-06-20 | PTCT | 0.029% | 1.3% | 1799 |
| WLL@2004-01-02 | WLL | -0.026% | -1.1% | 2052 |
| GKOS@2015-06-25 | GKOS | 0.026% | 1.1% | 1335 |
| INSM@2004-01-02 | INSM | 0.026% | 1.1% | 2055 |
| TGI@2004-01-02 | TGI | 0.025% | 1.1% | 2517 |
| HRTX@2014-01-23 | HRTX | 0.025% | 1.1% | 1616 |
| FOSL@2004-01-02 | FOSL | -0.025% | -1.1% | 2049 |
| MRTX@2013-07-15 | MRTX | -0.024% | -1.0% | 1070 |
| CLR@2007-05-15 | CLR | -0.024% | -1.0% | 2508 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00119 | 281.1% | -0.3332% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00113 | 193.5% | -0.2180% | -1.0% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00075 | 229.0% | -0.1728% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00094 | 171.6% | 0.1616% | 0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00088 | 170.8% | 0.1495% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00112 | 130.4% | 0.1461% | 0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00091 | 151.2% | -0.1378% | -0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00117 | 109.7% | 0.1288% | 0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00080 | 140.1% | 0.1126% | 0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00098 | 112.2% | -0.1098% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.98

- Top 1% of name-days: 48% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 2.56% against 2.47%).
- Against the market: long side 1.44% a year (Sharpe 1.17), short side 1.03% (Sharpe 0.75; positive = its names lagged the market); long share 58%. Raw: long 9.29%, short -6.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.77% | 0.78 | 0.33 |
| mid | 38% | 0.95% | 0.90 | 0.33 |
| high | 30% | 0.75% | 0.66 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.038% | -1.5% | 1964 |
| INSM@2004-01-02 | INSM | 0.036% | 1.5% | 2036 |
| CSTM@2013-05-23 | CSTM | 0.028% | 1.1% | 1681 |
| LL@2007-11-09 | LL | 0.027% | 1.1% | 2000 |
| HRTX@2014-01-23 | HRTX | 0.026% | 1.1% | 1614 |
| TK@2004-01-02 | TK | -0.025% | -1.0% | 1740 |
| GKOS@2015-06-25 | GKOS | 0.024% | 1.0% | 1319 |
| AHC@2004-01-02 | HES | 0.024% | 1.0% | 2512 |
| KRYS@2017-09-20 | KRYS | 0.023% | 0.9% | 588 |
| WLL@2004-01-02 | WLL | -0.023% | -0.9% | 1988 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00102 | 281.1% | -0.2867% | -1.2% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00076 | 229.0% | -0.1751% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00095 | 171.6% | 0.1633% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00084 | 193.5% | -0.1627% | -0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00094 | 170.8% | 0.1601% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00102 | 130.4% | 0.1325% | 0.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00084 | 151.2% | -0.1272% | -0.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00104 | 121.7% | 0.1270% | 0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00110 | 108.0% | -0.1192% | -0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00102 | 112.2% | -0.1147% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.10 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **1,010**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
