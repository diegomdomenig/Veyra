# r2_nw3_bad_news_drift_asymmetry__ctrl_1530_neg_nonews

[1530] contrast for __1530_neg: the negative leg where no article of any kind is known by 15:30 of t, against every other name at 0.

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.09** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.17 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.01 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 503% / 14% / 222% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.21 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 44% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.09 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.33 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | -0.72% |
| daily turnover | 5.3% |
| cost-model cost a year | 1.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.08% / 0.15% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.64.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | -0.01 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.03 | -0.03 |
| residual Sharpe after momentum and reversal | 0.17 | -0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.01 | -0.14 |
| rank IC x 100 | 0.02 | -0.18 |
| IC t-stat | 0.21 | -1.98 |
| P&L t-stat, gross, unsmoothed | -0.09 | -0.10 |
| Sharpe, gross, best-net half-life | 0.09 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.40 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.09 | **0.17** | 0.22 | -0.17 | 0.30 |
| unsmoothed (h0) | -0.03 | 0.66 | -0.02 | -0.34 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.32 | -0.35 | -0.12 | -0.01 | 0.09 | -0.13 | 0.41 | 0.28 | 0.14 | 0.20 | -0.17 | -0.29 | -0.18 | -0.24 | 0.05 | 0.40 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.96 | -0.03 | -3.79% | 3.48% | 27.6% |
| 2 | -1.67 | -0.35 | -3.24% | 2.31% | 18.3% |
| 5 | -1.47 | -0.43 | -2.88% | 1.78% | 14.2% |
| 10 | -1.22 | -0.41 | -2.44% | 1.37% | 10.9% |
| 20 | -0.90 | -0.28 | -1.85% | 1.03% | 8.1% |
| 40 | -0.53 | -0.05 | -1.13% | 0.77% | 6.1% |
| 60 | -0.33 | 0.09 | -0.72% | 0.67% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.00 | -0.07 | -0.07 | -0.06 | -0.02 | -0.00 | -0.04 | -0.06 | -0.08 | -0.13 | -0.16 | -0.12 | -0.07 | -0.09 | -0.08 | -0.10 | -0.08 | -0.08 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | -0.21 | -0.77 | 0.95 | -2.23 | -0.21 | -0.77 |
| 2013 | 0.41 | 1.91 | 1.41 | 1.21 | -2.12 | 1.91 | 1.41 |
| 2014 | 0.70 | 1.43 | 1.02 | 2.59 | 0.52 | 1.43 | 1.02 |
| 2015 | 0.28 | 1.71 | 1.40 | 0.88 | -1.39 | 1.71 | 1.40 |
| 2016 | -0.04 | -1.76 | -2.22 | -0.85 | -3.00 | -1.76 | -2.22 |
| 2017 | -0.37 | -0.38 | -0.92 | -0.78 | -3.75 | -0.38 | -0.92 |
| 2018 | -0.29 | 0.36 | -0.18 | -1.02 | -4.03 | 0.36 | -0.18 |
| 2019 | -0.23 | -1.25 | -1.76 | 0.01 | -2.43 | -1.25 | -1.76 |
| 2020 | -0.30 | -0.72 | -1.04 | -0.94 | -1.94 | -0.72 | -1.04 |
| 2021 | -0.17 | -0.36 | -0.80 | -0.74 | -2.34 | -0.36 | -0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.09

- Top 1% of name-days: 503% of the gross P&L (14% of the absolute contributions); top 10 names: 222%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.03% against 0.20%).
- Against the market: long side 0.08% a year (Sharpe 0.07), short side 0.15% (Sharpe 0.12; positive = its names lagged the market); long share 33%. Raw: long 7.92%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 186% | 0.37% | 0.36 | 0.36 |
| mid | -171% | -0.34% | -0.27 | 0.32 |
| high | 84% | 0.17% | 0.18 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.063% | 32.1% | 2517 |
| ESV@2004-01-02 |  | -0.062% | -31.5% | 1658 |
| CTRN@2005-05-18 | CTRN | 0.062% | 31.3% | 2517 |
| AMZN@2004-01-02 | AMZN | 0.059% | 29.9% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.058% | 29.5% | 2517 |
| AAPL@2004-01-02 | AAPL | 0.057% | 29.1% | 2517 |
| ZGNX@2010-11-23 | ZGNX | 0.052% | 26.3% | 1574 |
| IPAR@2004-01-02 | IPAR | 0.050% | 25.6% | 2517 |
| MRTN@2004-01-02 | MRTN | 0.050% | 25.5% | 2517 |
| IFRX@2017-11-08 | IFRX | 0.047% | 23.8% | 20 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00588 | -91.8% | 0.5396% | 27.4% | yes |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00237 | 172.2% | 0.4076% | 20.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00136 | 281.1% | 0.3826% | 19.4% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00316 | 110.5% | -0.3490% | -17.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00151 | 121.7% | -0.1841% | -9.3% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00203 | 76.3% | -0.1548% | -7.9% |  |
| 2017-04-04 | GNCMA@2004-01-02 | GNCMA | 0.00224 | 62.4% | 0.1398% | 7.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00096 | 145.0% | -0.1394% | -7.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00115 | 112.4% | 0.1292% | 6.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00107 | 120.1% | 0.1285% | 6.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: 402% of the gross P&L (12% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.08% against -0.06%).
- Against the market: long side -0.20% a year (Sharpe -0.24), short side 0.17% (Sharpe 0.14; positive = its names lagged the market); long share 686%. Raw: long 7.64%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -580% | 0.33% | 0.41 | 0.34 |
| mid | 441% | -0.25% | -0.23 | 0.33 |
| high | 239% | -0.14% | -0.18 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSRO@2012-06-28 |  | -0.036% | 62.1% | 1407 |
| AVII@2004-01-02 | SRPT | -0.034% | 59.0% | 2328 |
| ALLK@2018-07-19 | ALLK | -0.030% | 52.6% | 610 |
| ICPT@2012-10-11 | ICPT | 0.029% | -51.3% | 2014 |
| ESPR@2013-06-26 | ESPR | -0.026% | 44.7% | 1762 |
| SPWRA@2008-09-30 | SPWR | -0.025% | 44.4% | 2331 |
| TGH@2007-10-10 | TGH | 0.025% | -44.3% | 2517 |
| VVI@2004-01-02 | VVI | 0.025% | -43.3% | 2517 |
| ALDR@2014-05-08 |  | 0.024% | -42.1% | 1093 |
| EROS@2013-11-13 | EROS | 0.024% | -41.4% | 963 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00193 | 108.0% | -0.2088% | 36.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00065 | 295.4% | -0.1918% | 33.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00182 | 92.6% | -0.1688% | 29.4% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00187 | -87.3% | 0.1631% | -28.4% | yes |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00169 | -91.8% | 0.1554% | -27.1% | yes |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00096 | 145.0% | -0.1389% | 24.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00078 | 168.1% | -0.1307% | 22.8% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.00162 | 79.9% | -0.1294% | 22.5% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00179 | -72.0% | 0.1291% | -22.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00101 | 124.5% | -0.1263% | 22.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.05 | -0.18 |

## Trials

Trials in this window, every evaluation counted: **33,952**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
