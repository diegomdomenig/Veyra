# r2_nw3_bad_news_drift_asymmetry__ctrl_nonews

No-news contrast: the main's asymmetric score on NONEWS days (no article of any kind), gated.

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.17** |
| Sharpe, gross, unsmoothed | -0.69 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.33 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.23 / -0.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 287% / 14% / -10% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.00 |
| IC t-stat (Newey-West, 10 lags) | 0.01 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.68 |
| Sharpe, net, traded one session later | -0.64 |
| Sharpe, net of the cost model ($100M) | -1.29 |
| annual return, net of 5 bps | -1.45% |
| daily turnover | 6.6% |
| cost-model cost a year | 2.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.36% / -0.02% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.17 | -0.10 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.69 | -0.61 |
| residual Sharpe after momentum and reversal | -0.33 | 0.01 |
| Sharpe, gross, returns clipped at ±30% | -0.23 | -0.16 |
| rank IC x 100 | 0.00 | -0.11 |
| IC t-stat | 0.01 | -1.15 |
| P&L t-stat, gross, unsmoothed | -2.03 | -1.97 |
| Sharpe, gross, best-net half-life | -0.17 | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 | -0.52 |
| best-net half-life | 60 | 60 |
| style R² | 0.53 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.17 | **-0.33** | 0.32 | -0.15 | 0.52 |
| unsmoothed (h0) | -0.69 | -0.16 | 0.01 | -0.40 | 0.57 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.21 | -0.29 | -0.03 | 0.08 | -0.02 | -0.12 | 0.61 | 0.21 | 0.24 | 0.25 | -0.31 | -0.36 | -0.23 | -0.23 | 0.15 | 0.53 | -0.92 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.75 | -0.69 | -7.38% | 5.79% | 45.9% |
| 2 | -2.70 | -0.81 | -5.35% | 3.50% | 27.8% |
| 5 | -2.23 | -0.81 | -4.26% | 2.46% | 19.5% |
| 10 | -1.88 | -0.80 | -3.55% | 1.79% | 14.2% |
| 20 | -1.43 | -0.63 | -2.76% | 1.29% | 10.2% |
| 40 | -0.94 | -0.35 | -1.93% | 0.96% | 7.6% |
| 60 | -0.68 | -0.17 | -1.45% | 0.83% | 6.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | -0.08 | -0.02 | 0.08 | 0.06 | 0.05 | 0.07 | 0.06 | 0.07 | -0.01 | -0.11 | -0.12 | -0.04 | 0.01 | -0.02 | -0.04 | -0.02 | -0.03 | -0.03 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | -1.28 | -1.98 | -2.03 | -7.10 | -1.28 | -1.98 |
| 2013 | 0.18 | 1.37 | 0.65 | 0.75 | -4.51 | 1.37 | 0.65 |
| 2014 | 0.10 | 1.20 | 0.61 | 1.52 | -2.17 | 1.20 | 0.61 |
| 2015 | 0.06 | 1.06 | 0.66 | -0.02 | -3.47 | 1.06 | 0.66 |
| 2016 | 0.19 | -1.40 | -2.05 | 0.19 | -3.37 | -1.40 | -2.05 |
| 2017 | -0.16 | -0.62 | -1.29 | -1.80 | -5.96 | -0.62 | -1.29 |
| 2018 | -0.13 | 0.59 | 0.04 | -1.47 | -5.63 | 0.59 | 0.04 |
| 2019 | 0.06 | -0.83 | -1.30 | -0.35 | -3.93 | -0.83 | -1.30 |
| 2020 | -0.27 | -0.93 | -1.26 | -1.93 | -3.50 | -0.93 | -1.26 |
| 2021 | 0.10 | -0.69 | -1.25 | -0.89 | -3.61 | -0.69 | -1.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.17

- Top 1% of name-days: 287% of the gross P&L (14% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe -0.23 (return a year -0.47% against -0.37%).
- Against the market: long side -0.36% a year (Sharpe -0.33), short side -0.02% (Sharpe -0.01; positive = its names lagged the market); long share 95%. Raw: long 7.50%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 147% | -0.55% | -0.53 | 0.35 |
| mid | -107% | 0.40% | 0.38 | 0.34 |
| high | 60% | -0.22% | -0.26 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IFRX@2017-11-08 | IFRX | 0.092% | -24.6% | 20 |
| MRNA@2018-12-07 | MRNA | -0.050% | 13.3% | 525 |
| ALLK@2018-07-19 | ALLK | -0.043% | 11.4% | 609 |
| MVIS@2004-01-02 | MVIS | 0.042% | -11.3% | 232 |
| PCRX@2011-02-03 | PCRX | -0.036% | 9.6% | 2347 |
| CLVS@2011-11-16 | CLVS | 0.035% | -9.4% | 1866 |
| ITCI@2014-01-31 | ITCI | -0.034% | 9.0% | 1595 |
| EDMC@2009-10-02 | EDMC | 0.033% | -8.7% | 147 |
| ZONA@2004-01-02 | RPRX | -0.033% | 8.7% | 674 |
| ARIA@2004-01-02 |  | 0.030% | -8.1% | 1257 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.01106 | -91.8% | 1.0155% | -27.3% | yes |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00309 | 110.5% | -0.3415% | 9.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00095 | 295.4% | 0.2800% | -7.5% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00339 | 76.3% | -0.2586% | 6.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00121 | 193.5% | -0.2349% | 6.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00125 | 171.6% | -0.2150% | 5.8% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.00276 | -68.8% | 0.1899% | -5.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00152 | 120.1% | 0.1826% | -4.9% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00189 | 95.9% | -0.1816% | 4.9% |  |
| 2017-09-11 | HIIQ@2013-02-08 | HIIQ | -0.00812 | -21.9% | 0.1778% | -4.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.69

- Top 1% of name-days: 71% of the gross P&L (13% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe -0.74 (return a year -1.42% against -1.34%).
- Against the market: long side -0.53% a year (Sharpe -0.60), short side -0.82% (Sharpe -0.57; positive = its names lagged the market); long share 39%. Raw: long 7.35%, short -8.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | -0.12% | -0.12 | 0.35 |
| mid | 23% | -0.31% | -0.30 | 0.34 |
| high | 68% | -0.91% | -1.12 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MXWL@2004-01-02 | MXWL | 0.036% | -2.7% | 779 |
| PANL@2004-01-02 | OLED | 0.036% | -2.7% | 1788 |
| WATT@2014-03-28 | WATT | -0.035% | 2.6% | 443 |
| SA@2004-04-20 | SA | 0.035% | -2.6% | 2183 |
| BTE@2006-03-27 | BTE | 0.035% | -2.6% | 931 |
| NTLA@2016-05-06 | NTLA | -0.030% | 2.2% | 833 |
| OSG@2004-01-02 | OSG | 0.030% | -2.2% | 189 |
| ICPT@2012-10-11 | ICPT | 0.029% | -2.1% | 1323 |
| OAS@2010-06-17 | OAS | -0.028% | 2.1% | 1673 |
| KLIC@2004-01-02 | KLIC | 0.028% | -2.1% | 1995 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00105 | 230.9% | 0.2433% | -1.8% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00252 | -91.8% | 0.2318% | -1.7% | yes |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00079 | 281.1% | 0.2225% | -1.7% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00254 | -87.3% | 0.2218% | -1.7% | yes |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00175 | 119.6% | -0.2091% | 1.6% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | -0.00282 | -69.2% | 0.1951% | -1.5% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | -0.00311 | -62.2% | 0.1933% | -1.4% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00231 | 83.4% | -0.1924% | 1.4% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00247 | -72.0% | 0.1776% | -1.3% |  |
| 2015-06-01 | IMGN@2004-01-02 | IMGN | -0.00238 | 71.9% | -0.1715% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.01 | -0.18 |

## Trials

Trials in this window, every evaluation counted: **33,364**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
