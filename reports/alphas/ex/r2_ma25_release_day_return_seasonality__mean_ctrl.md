# r2_ma25_release_day_return_seasonality__mean_ctrl

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: control: the same score on the eves of sessions with no macro calendar event of any kind (the plain mean of e over the past events (not its t-statistic)).

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.08** |
| Sharpe, gross, unsmoothed | -0.16 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.14 / -0.38 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.15 / -0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -303% / 12% / -91% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.75 |
| IC t-stat (Newey-West, 10 lags) | 2.27 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 2.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.54 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -0.43% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / -0.55% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.08 | 0.01 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | -0.16 | -0.21 |
| residual Sharpe after momentum and reversal | -0.14 | -0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | 0.07 |
| rank IC x 100 | 0.17 | 0.20 |
| IC t-stat | 2.27 | 2.32 |
| P&L t-stat, gross, unsmoothed | -0.54 | -0.72 |
| Sharpe, gross, best-net half-life | 0.07 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.28 |
| best-net half-life | 10 | 5 |
| style R² | 0.36 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.08 | **-0.14** | 0.21 | -0.01 | 0.35 |
| unsmoothed (h0) | -0.16 | -0.38 | 0.17 | -0.02 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.08 | 0.18 | 0.04 | -0.06 | 0.07 | 0.55 | -0.04 | 0.30 | 0.14 | -0.23 | -0.25 | -0.18 | -0.19 | 0.19 | 0.36 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.47 | -0.16 | -5.10% | 4.68% | 37.1% |
| 2 | -0.29 | 0.08 | -0.47% | 0.35% | 2.8% |
| 5 | -0.27 | 0.08 | -0.43% | 0.31% | 2.5% |
| 10 | -0.27 | 0.07 | -0.43% | 0.29% | 2.3% |
| 20 | -0.28 | 0.05 | -0.43% | 0.27% | 2.1% |
| 40 | -0.29 | 0.03 | -0.45% | 0.26% | 2.0% |
| 60 | -0.30 | 0.03 | -0.46% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.19 | 0.16 | 0.15 | 0.19 | 0.23 | 0.21 | 0.14 | 0.14 | 0.20 | 0.14 | 0.20 | 0.18 | 0.19 | 0.13 | 0.15 | 0.21 | 0.19 | 0.21 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 0.52 | 0.07 | 0.68 | -3.07 | 0.58 | 0.18 |
| 2013 | 0.05 | -0.81 | -1.35 | 0.16 | -4.29 | -1.00 | -1.47 |
| 2014 | 0.09 | -0.93 | -1.44 | -1.14 | -5.53 | -0.82 | -1.28 |
| 2015 | 0.29 | 1.01 | 0.57 | 0.67 | -3.82 | 1.07 | 0.67 |
| 2016 | -0.25 | -1.20 | -1.65 | -1.47 | -5.14 | -1.19 | -1.58 |
| 2017 | 0.16 | 0.53 | 0.11 | -0.21 | -3.80 | 0.37 | -0.01 |
| 2018 | 0.31 | 0.78 | 0.39 | 0.21 | -3.51 | 0.66 | 0.31 |
| 2019 | 0.12 | 0.68 | 0.38 | -0.00 | -2.92 | 0.74 | 0.46 |
| 2020 | 0.36 | -0.36 | -0.64 | -0.97 | -2.96 | -0.37 | -0.63 |
| 2021 | 0.31 | 0.35 | -0.00 | 0.88 | -2.60 | 0.35 | 0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.08

- Top 1% of name-days: -303% of the gross P&L (12% of the absolute contributions); top 10 names: -91%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.23% against 0.14%).
- Against the market: long side 0.70% a year (Sharpe 0.71), short side -0.56% (Sharpe -0.51; positive = its names lagged the market); long share 496%. Raw: long 8.56%, short -8.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -30% | -0.04% | -0.04 | 0.34 |
| mid | -149% | -0.20% | -0.22 | 0.34 |
| high | 279% | 0.38% | 0.43 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.044% | 32.5% | 758 |
| CRC@2014-12-01 | CRC | -0.043% | -31.5% | 623 |
| ITCI@2014-01-31 | ITCI | 0.042% | 31.0% | 1277 |
| SPWRA@2008-09-30 | SPWR | -0.040% | -29.9% | 2331 |
| WTW@2004-01-02 | WW | 0.038% | 28.1% | 2411 |
| INCY@2004-01-02 | INCY | -0.035% | -25.6% | 2517 |
| ABFS@2004-01-02 | ARCB | -0.033% | -24.4% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.033% | -24.2% | 2517 |
| UNFI@2004-01-02 | UNFI | -0.032% | -23.6% | 2517 |
| ALNY@2004-05-28 | ALNY | -0.032% | -23.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00113 | 193.5% | 0.2177% | 16.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00121 | 172.2% | 0.2076% | 15.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00112 | 171.6% | -0.1913% | -14.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00131 | 145.0% | -0.1892% | -14.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00117 | 151.2% | 0.1774% | 13.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00129 | 120.1% | -0.1551% | -11.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00123 | 121.7% | -0.1490% | -11.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00133 | 112.2% | -0.1488% | -11.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00113 | 119.6% | -0.1356% | -10.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00093 | 146.0% | -0.1353% | -10.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.16

- Top 1% of name-days: 261% of the gross P&L (12% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe -0.10 (return a year -0.14% against -0.23%).
- Against the market: long side 0.37% a year (Sharpe 0.42), short side -0.60% (Sharpe -0.62; positive = its names lagged the market); long share -165%. Raw: long 5.71%, short -5.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | -0.08% | -0.09 | 0.26 |
| mid | 157% | -0.37% | -0.44 | 0.26 |
| high | -89% | 0.21% | 0.27 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | -0.040% | 17.3% | 1774 |
| ITCI@2014-01-31 | ITCI | 0.036% | -15.4% | 969 |
| CRC@2014-12-01 | CRC | -0.035% | 14.9% | 468 |
| NVAX@2004-01-02 | NVAX | 0.034% | -14.4% | 750 |
| DKS@2004-01-02 | DKS | -0.032% | 13.8% | 1916 |
| SGMS@2004-01-02 | SGMS | -0.031% | 13.3% | 1916 |
| TGTX@2013-05-30 | TGTX | -0.031% | 13.2% | 959 |
| ENPH@2012-03-30 | ENPH | 0.031% | -13.2% | 571 |
| WTW@2004-01-02 | WW | 0.030% | -12.9% | 1836 |
| ABFS@2004-01-02 | ARCB | -0.029% | 12.6% | 1916 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00112 | 193.5% | 0.2159% | -9.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00119 | 172.2% | 0.2056% | -8.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00111 | 171.6% | -0.1912% | 8.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00130 | 145.0% | -0.1891% | 8.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00117 | 151.2% | 0.1775% | -7.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00128 | 120.1% | -0.1531% | 6.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00134 | 112.2% | -0.1499% | 6.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00122 | 121.7% | -0.1486% | 6.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00113 | 119.6% | -0.1354% | 5.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00092 | 146.0% | -0.1340% | 5.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.24 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **52,810**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
