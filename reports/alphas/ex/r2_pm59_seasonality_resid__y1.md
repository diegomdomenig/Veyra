# r2_pm59_seasonality_resid__y1

enow over year 1 only (lag profile).

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.02** |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.30 / -0.34 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.03 / -0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1729% / 14% / 518% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.62 |
| IC t-stat (Newey-West, 10 lags) | 1.92 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.56 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.74 |
| annual return, net of 5 bps | -0.87% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.06% / 0.00% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.02 | -0.08 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.18 | -0.23 |
| residual Sharpe after momentum and reversal | -0.30 | -0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.03 | -0.02 |
| rank IC x 100 | 0.17 | 0.23 |
| IC t-stat | 1.92 | 2.04 |
| P&L t-stat, gross, unsmoothed | -0.56 | -0.70 |
| Sharpe, gross, best-net half-life | -0.02 | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.33 |
| best-net half-life | 60 | 60 |
| style R² | 0.53 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.02 | **-0.30** | 0.27 | 0.04 | 0.26 |
| unsmoothed (h0) | -0.18 | -0.34 | 0.16 | -0.01 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.05 | 0.15 | 0.06 | -0.04 | 0.03 | 0.50 | -0.07 | 0.62 | -0.09 | -0.36 | -0.34 | -0.22 | -0.31 | 0.29 | 0.53 | -0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.33 | -0.18 | -4.41% | 3.82% | 30.3% |
| 2 | -1.32 | -0.25 | -2.52% | 1.78% | 14.2% |
| 5 | -1.07 | -0.27 | -2.08% | 1.30% | 10.3% |
| 10 | -0.92 | -0.28 | -1.82% | 1.02% | 8.1% |
| 20 | -0.74 | -0.23 | -1.53% | 0.80% | 6.3% |
| 40 | -0.51 | -0.12 | -1.15% | 0.63% | 5.0% |
| 60 | -0.37 | -0.02 | -0.87% | 0.56% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.11 | 0.10 | 0.08 | 0.06 | 0.07 | 0.04 | 0.04 | 0.03 | 0.02 | -0.00 | -0.01 | 0.02 | -0.02 | -0.03 | -0.04 | -0.03 | -0.02 | -0.04 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.74 | 0.42 | -0.04 | 2.81 | -0.38 | 0.42 | -0.04 |
| 2013 | 0.27 | 0.93 | 0.45 | 0.77 | -2.12 | 0.93 | 0.45 |
| 2014 | 0.55 | 0.09 | -0.40 | 1.22 | -1.48 | 0.09 | -0.40 |
| 2015 | 0.85 | 1.06 | 0.73 | 1.27 | -0.52 | 1.06 | 0.73 |
| 2016 | -0.21 | -1.33 | -1.58 | -2.06 | -3.98 | -1.33 | -1.58 |
| 2017 | 0.84 | -0.68 | -1.15 | 1.26 | -1.18 | -0.68 | -1.15 |
| 2018 | -0.22 | -1.27 | -1.64 | -0.82 | -3.29 | -1.27 | -1.64 |
| 2019 | -0.88 | -0.51 | -0.86 | -2.90 | -5.43 | -0.51 | -0.86 |
| 2020 | -0.31 | 1.49 | 1.18 | -1.96 | -3.45 | 1.49 | 1.18 |
| 2021 | 0.08 | -0.24 | -0.51 | 0.34 | -1.60 | -0.24 | -0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.02

- Top 1% of name-days: 1729% of the gross P&L (14% of the absolute contributions); top 10 names: 518%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.07% against -0.06%).
- Against the market: long side -0.06% a year (Sharpe -0.04), short side 0.00% (Sharpe 0.00; positive = its names lagged the market); long share 105%. Raw: long 7.80%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -419% | 0.24% | 0.24 | 0.34 |
| mid | 23% | -0.01% | -0.01 | 0.34 |
| high | 496% | -0.28% | -0.25 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.102% | 180.9% | 2285 |
| ICPT@2012-10-11 | ICPT | 0.072% | -127.0% | 2014 |
| X@2004-01-02 | X | -0.039% | 68.9% | 2517 |
| CPE@2004-01-02 | CPE | -0.036% | 64.2% | 1426 |
| MVIS@2004-01-02 | MVIS | -0.035% | 62.0% | 232 |
| TLRY@2018-07-19 | TLRY | -0.031% | 55.6% | 588 |
| DVAX@2004-02-19 | DVAX | -0.031% | 54.8% | 1029 |
| ADXS@2013-10-17 | ADXS | -0.031% | 54.6% | 653 |
| SOLR@2008-07-24 |  | -0.029% | 52.0% | 506 |
| AEOS@2004-01-02 | AEO | -0.029% | 51.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00178 | 281.1% | 0.5001% | -88.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00206 | 134.8% | -0.2783% | 49.4% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00262 | 87.3% | 0.2288% | -40.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00131 | 151.2% | 0.1984% | -35.2% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00215 | -91.8% | 0.1970% | -34.9% | yes |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00115 | 170.8% | -0.1961% | 34.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00209 | 92.7% | -0.1940% | 34.4% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00199 | -81.2% | -0.1614% | 28.6% | yes |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00176 | 91.1% | 0.1600% | -28.4% |  |
| 2020-12-23 | FCEL@2004-01-02 | FCEL | 0.00642 | 24.9% | 0.1598% | -28.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.18

- Top 1% of name-days: 196% of the gross P&L (13% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -0.31% against -0.34%).
- Against the market: long side 0.13% a year (Sharpe 0.11), short side -0.47% (Sharpe -0.43; positive = its names lagged the market); long share -37%. Raw: long 7.99%, short -8.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | -0.13% | -0.13 | 0.34 |
| mid | 0% | -0.00% | -0.00 | 0.34 |
| high | 61% | -0.21% | -0.25 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WKHS@2016-01-07 | WKHS | 0.033% | -9.8% | 379 |
| PTLA@2013-05-22 |  | -0.033% | 9.8% | 1446 |
| SZI@2004-05-12 | XPO | -0.032% | 9.4% | 2370 |
| FLGT@2016-09-29 | FLGT | 0.031% | -9.1% | 442 |
| IPOA@2017-09-29 | SPCE | 0.030% | -8.9% | 545 |
| ICPT@2012-10-11 | ICPT | 0.030% | -8.9% | 2014 |
| SAH@2004-01-02 | SAH | 0.027% | -7.9% | 2517 |
| DERM@2014-10-03 |  | -0.026% | 7.7% | 755 |
| DXCM@2005-04-14 | DXCM | 0.026% | -7.7% | 2517 |
| AEOS@2004-01-02 | AEO | -0.026% | 7.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00080 | 295.4% | -0.2350% | 6.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00176 | 124.5% | -0.2192% | 6.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00132 | 146.0% | -0.1924% | 5.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00143 | 130.4% | 0.1870% | -5.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00136 | 112.4% | -0.1528% | 4.5% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | 0.00192 | -78.8% | -0.1515% | 4.5% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00163 | 92.4% | 0.1503% | -4.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00083 | 168.1% | -0.1392% | 4.1% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00150 | 91.1% | 0.1369% | -4.0% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00165 | 81.4% | 0.1343% | -4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.25 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **45,040**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
