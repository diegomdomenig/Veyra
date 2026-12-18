# r2_nw3_bad_news_drift_asymmetry__ctrl_neg_nonews

Contrast for __neg: the negative leg on NONEWS days, against every other name at 0.

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.21** |
| Sharpe, gross, unsmoothed | -0.51 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.25 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.12 / -0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 122% / 14% / 113% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.16 |
| IC t-stat (Newey-West, 10 lags) | -0.45 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 42% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.59 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | -0.48% |
| daily turnover | 5.6% |
| cost-model cost a year | 1.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.30% / 0.21% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.64.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.05 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.51 | -0.47 |
| residual Sharpe after momentum and reversal | 0.25 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.12 | -0.08 |
| rank IC x 100 | -0.04 | -0.21 |
| IC t-stat | -0.45 | -2.30 |
| P&L t-stat, gross, unsmoothed | -1.59 | -1.55 |
| Sharpe, gross, best-net half-life | 0.21 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.42 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.21 | **0.25** | 0.25 | -0.14 | 0.33 |
| unsmoothed (h0) | -0.51 | 0.01 | 0.00 | -0.32 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.31 | -0.34 | -0.08 | -0.01 | 0.08 | -0.04 | 0.46 | 0.22 | 0.17 | 0.19 | -0.21 | -0.33 | -0.21 | -0.27 | 0.09 | 0.42 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.55 | -0.51 | -4.64% | 3.46% | 27.4% |
| 2 | -2.03 | -0.60 | -3.74% | 2.40% | 19.0% |
| 5 | -1.69 | -0.57 | -3.19% | 1.86% | 14.7% |
| 10 | -1.33 | -0.47 | -2.61% | 1.43% | 11.3% |
| 20 | -0.90 | -0.25 | -1.84% | 1.07% | 8.5% |
| 40 | -0.45 | 0.04 | -0.98% | 0.82% | 6.5% |
| 60 | -0.22 | 0.21 | -0.48% | 0.71% | 5.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.10 | -0.12 | -0.10 | -0.03 | -0.01 | -0.03 | -0.07 | -0.10 | -0.18 | -0.19 | -0.12 | -0.06 | -0.08 | -0.08 | -0.08 | -0.08 | -0.08 | -0.08 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.00 | -0.17 | -0.74 | -0.77 | -4.15 | -0.17 | -0.74 |
| 2013 | 0.47 | 1.88 | 1.38 | 1.01 | -2.20 | 1.88 | 1.38 |
| 2014 | 0.49 | 1.60 | 1.18 | 1.88 | -0.22 | 1.60 | 1.18 |
| 2015 | 0.33 | 1.72 | 1.40 | 0.71 | -1.69 | 1.72 | 1.40 |
| 2016 | -0.08 | -1.66 | -2.13 | -0.92 | -3.31 | -1.66 | -2.13 |
| 2017 | -0.34 | -0.45 | -1.01 | -1.15 | -3.95 | -0.45 | -1.01 |
| 2018 | -0.37 | 1.05 | 0.51 | -1.38 | -4.31 | 1.05 | 0.51 |
| 2019 | -0.28 | -1.42 | -1.91 | -0.59 | -3.21 | -1.42 | -1.91 |
| 2020 | -0.22 | -0.55 | -0.88 | -1.23 | -2.32 | -0.55 | -0.88 |
| 2021 | -0.38 | -0.05 | -0.49 | -1.92 | -3.65 | -0.05 | -0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.21

- Top 1% of name-days: 122% of the gross P&L (14% of the absolute contributions); top 10 names: 113%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.27% against 0.47%).
- Against the market: long side 0.30% a year (Sharpe 0.25), short side 0.21% (Sharpe 0.15; positive = its names lagged the market); long share 60%. Raw: long 8.14%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.00% | -0.00 | 0.33 |
| mid | 57% | 0.27% | 0.24 | 0.33 |
| high | 44% | 0.21% | 0.20 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.063% | 13.4% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.061% | 12.9% | 2517 |
| AAPL@2004-01-02 | AAPL | 0.059% | 12.5% | 2517 |
| AMZN@2004-01-02 | AMZN | 0.059% | 12.5% | 2517 |
| IFRX@2017-11-08 | IFRX | 0.054% | 11.3% | 20 |
| FB@2012-05-18 | FB | 0.053% | 11.2% | 2162 |
| GME@2004-01-02 | GME | 0.050% | 10.5% | 2285 |
| AVII@2004-01-02 | SRPT | 0.046% | 9.7% | 2328 |
| ACAD@2004-05-27 | ACAD | 0.046% | 9.6% | 2245 |
| MSFT@2004-01-02 | MSFT | 0.044% | 9.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00668 | -91.8% | 0.6132% | 13.0% | yes |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00154 | 281.1% | 0.4317% | 9.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00179 | 121.7% | -0.2183% | -4.6% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00264 | 76.3% | -0.2017% | -4.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00082 | 199.7% | 0.1633% | 3.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00101 | 134.8% | 0.1368% | 2.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00121 | 112.4% | 0.1362% | 2.9% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00150 | 88.3% | 0.1323% | 2.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00077 | 168.1% | -0.1290% | -2.7% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.00263 | -48.6% | -0.1279% | -2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.51

- Top 1% of name-days: 64% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe -0.57 (return a year -1.00% against -0.93%).
- Against the market: long side -0.59% a year (Sharpe -0.71), short side -0.32% (Sharpe -0.29; positive = its names lagged the market); long share 64%. Raw: long 7.27%, short -8.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | 0.00% | 0.00 | 0.33 |
| mid | 54% | -0.51% | -0.51 | 0.34 |
| high | 46% | -0.43% | -0.54 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALLK@2018-07-19 | ALLK | -0.034% | 3.6% | 610 |
| CRC@2014-12-01 | CRC | -0.034% | 3.6% | 943 |
| MXWL@2004-01-02 | MXWL | 0.034% | -3.6% | 901 |
| EROS@2013-11-13 | EROS | 0.029% | -3.1% | 963 |
| SPWRA@2008-09-30 | SPWR | -0.026% | 2.8% | 2331 |
| AVII@2004-01-02 | SRPT | -0.026% | 2.7% | 2328 |
| OSG@2004-01-02 | OSG | 0.025% | -2.7% | 210 |
| VVI@2004-01-02 | VVI | 0.024% | -2.6% | 2517 |
| PAYC@2014-04-15 | PAYC | -0.024% | 2.6% | 1701 |
| HEES@2006-01-31 | HEES | -0.023% | 2.5% | 2412 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00177 | -91.8% | 0.1627% | -1.8% | yes |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00172 | -87.3% | 0.1506% | -1.6% | yes |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00078 | 172.2% | -0.1351% | 1.5% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00184 | -72.0% | 0.1324% | -1.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00044 | 295.4% | -0.1314% | 1.4% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | -0.00210 | -62.2% | 0.1307% | -1.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00045 | 281.1% | 0.1268% | -1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00087 | 145.0% | -0.1260% | 1.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00099 | 124.5% | -0.1236% | 1.3% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.00202 | -60.0% | 0.1212% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | -0.05 | -0.16 |

## Trials

Trials in this window, every evaluation counted: **33,420**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
