# r2_pr3_ivol_term_structure__mad

Minus ln of the ratio of mean absolute residuals (21 vs 252 before it).

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.04** |
| Sharpe, gross, unsmoothed | -0.09 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.09 / -0.21 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.02 / -0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 123% / 13% / 546% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 1.52 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.53 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.75% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / -0.38% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.04 | 0.00 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.09 | -0.10 |
| residual Sharpe after momentum and reversal | -0.09 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | -0.02 | 0.01 |
| rank IC x 100 | 0.11 | 0.23 |
| IC t-stat | 1.52 | 2.96 |
| P&L t-stat, gross, unsmoothed | -0.26 | -0.35 |
| Sharpe, gross, best-net half-life | -0.01 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.40 |
| best-net half-life | 60 | 40 |
| style R² | 0.59 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.04 | **-0.09** | 0.19 | -0.02 | 0.18 |
| unsmoothed (h0) | -0.09 | -0.21 | 0.13 | -0.02 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.14 | 0.42 | -0.06 | -0.00 | 0.32 | 0.49 | -0.01 | 0.28 | -0.17 | -0.36 | -0.37 | -0.43 | -0.38 | 0.34 | 0.59 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.94 | -0.09 | -3.12% | 2.73% | 21.7% |
| 2 | -1.09 | -0.07 | -1.82% | 1.45% | 11.5% |
| 5 | -0.74 | 0.02 | -1.33% | 1.11% | 8.8% |
| 10 | -0.53 | 0.04 | -1.06% | 0.89% | 7.0% |
| 20 | -0.41 | 0.01 | -0.91% | 0.69% | 5.5% |
| 40 | -0.32 | 0.00 | -0.78% | 0.53% | 4.2% |
| 60 | -0.30 | -0.01 | -0.75% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.07 | 0.05 | 0.07 | 0.09 | 0.07 | 0.06 | 0.06 | 0.05 | 0.03 | 0.01 | -0.01 | 0.01 | 0.02 | 0.00 | -0.01 | -0.01 | -0.01 | -0.02 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | -0.69 | -1.68 | -0.03 | -2.91 | -0.86 | -1.37 |
| 2013 | 0.02 | -0.16 | -1.23 | -0.29 | -3.34 | 0.30 | -0.23 |
| 2014 | 0.24 | 0.46 | -0.41 | 0.06 | -2.36 | 0.50 | 0.01 |
| 2015 | 0.18 | 0.44 | -0.13 | -0.27 | -2.17 | 0.53 | 0.28 |
| 2016 | 0.07 | -2.56 | -3.20 | -2.25 | -4.31 | -2.72 | -3.01 |
| 2017 | 0.36 | 0.22 | -0.59 | 1.11 | -1.55 | 0.33 | -0.10 |
| 2018 | 0.02 | 0.74 | -0.01 | -0.37 | -2.80 | 1.09 | 0.74 |
| 2019 | 0.05 | -0.70 | -1.56 | -1.00 | -3.60 | -0.38 | -0.80 |
| 2020 | 0.65 | 1.64 | 1.35 | 1.65 | 0.72 | 1.35 | 1.18 |
| 2021 | -0.52 | -0.95 | -1.41 | -1.34 | -2.98 | -1.21 | -1.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.04

- Top 1% of name-days: 123% of the gross P&L (13% of the absolute contributions); top 10 names: 546%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.04% against 0.08%).
- Against the market: long side 0.41% a year (Sharpe 0.36), short side -0.29% (Sharpe -0.27; positive = its names lagged the market); long share 338%. Raw: long 8.25%, short -8.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -573% | -0.44% | -0.44 | 0.33 |
| mid | 58% | 0.04% | 0.04 | 0.33 |
| high | 615% | 0.47% | 0.50 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.072% | 94.0% | 985 |
| STRP@2013-08-01 |  | 0.053% | 69.2% | 366 |
| OMI@2004-01-02 | OMI | 0.046% | 60.5% | 2367 |
| DXCM@2005-04-14 | DXCM | 0.039% | 51.7% | 2444 |
| SEDG@2015-03-26 | SEDG | 0.038% | 49.5% | 1250 |
| ENPH@2012-03-30 | ENPH | 0.036% | 46.9% | 790 |
| SPWRA@2008-09-30 | SPWR | 0.034% | 44.9% | 2331 |
| GEB@2004-01-02 | INO | 0.034% | 44.4% | 1106 |
| TSLA@2010-06-29 | TSLA | 0.033% | 43.0% | 2444 |
| ABMD@2004-01-02 | ABMD | 0.032% | 41.9% | 2516 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00235 | 151.2% | 0.3557% | 46.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00167 | 119.6% | -0.1998% | -26.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00166 | 112.4% | 0.1865% | 24.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00145 | 121.7% | -0.1770% | -23.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00099 | 172.2% | -0.1706% | -22.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00101 | 168.1% | 0.1704% | 22.4% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00203 | 81.4% | 0.1649% | 21.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00107 | 145.0% | 0.1544% | 20.3% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00167 | 83.0% | -0.1383% | -18.2% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.00202 | 68.1% | 0.1377% | 18.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.09

- Top 1% of name-days: 296% of the gross P&L (12% of the absolute contributions); top 10 names: -113%.
- Returns clipped at ±30%: gross Sharpe -0.10 (return a year -0.15% against -0.14%).
- Against the market: long side 0.29% a year (Sharpe 0.31), short side -0.40% (Sharpe -0.43; positive = its names lagged the market); long share -254%. Raw: long 8.14%, short -8.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 293% | -0.41% | -0.45 | 0.33 |
| mid | -119% | 0.16% | 0.18 | 0.33 |
| high | -74% | 0.10% | 0.12 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.071% | -51.0% | 985 |
| OSTK@2004-01-02 | OSTK | -0.040% | 28.7% | 2181 |
| DXCM@2005-04-14 | DXCM | 0.036% | -25.9% | 2444 |
| OMI@2004-01-02 | OMI | 0.033% | -24.0% | 2367 |
| RUBI@2014-04-02 | MGNI | -0.033% | 23.9% | 745 |
| VSTO@2015-02-10 | VSTO | 0.032% | -23.5% | 1292 |
| ENPH@2012-03-30 | ENPH | 0.028% | -20.5% | 790 |
| NVDA@2004-01-02 | NVDA | 0.028% | -20.5% | 2517 |
| INSM@2004-01-02 | INSM | -0.028% | 20.2% | 1856 |
| ACAD@2004-05-27 | ACAD | 0.028% | -20.1% | 2046 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00125 | 170.8% | -0.2127% | 15.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00137 | 151.2% | 0.2064% | -14.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00107 | 172.2% | -0.1846% | 13.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00109 | 145.0% | 0.1579% | -11.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00131 | 119.6% | -0.1566% | 11.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00080 | 193.5% | -0.1544% | 11.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00090 | 168.1% | 0.1509% | -10.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00125 | 112.4% | 0.1405% | -10.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00113 | 121.7% | -0.1373% | 9.9% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00211 | 64.9% | 0.1367% | -9.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.25 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **6,400**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
