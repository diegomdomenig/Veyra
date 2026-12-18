# r2_nw8_soft_news_reversal__ctrl_nonews_dn_vsall

Contrast for __dn_vsall: NONEWS drops (z[k] <= -1), against every other name at 0.

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.90** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.45 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.94 / 0.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 96% / 12% / -2% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.26 |
| IC t-stat (Newey-West, 10 lags) | -0.76 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 63% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.16 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.90 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -1.07 |
| annual return, net of 5 bps | -0.54% |
| daily turnover | 11.5% |
| cost-model cost a year | 3.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.79% / 0.33% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.89 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.74 | 0.75 |
| residual Sharpe after momentum and reversal | 0.45 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.97 |
| rank IC x 100 | -0.07 | 0.20 |
| IC t-stat | -0.76 | 1.81 |
| P&L t-stat, gross, unsmoothed | 2.16 | 2.35 |
| Sharpe, gross, best-net half-life | 0.48 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.08 |
| best-net half-life | 20 | 10 |
| style R² | 0.47 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.90 | **0.45** | -0.00 | 0.48 | 0.65 |
| unsmoothed (h0) | 0.74 | 0.20 | 0.00 | 0.48 | 0.63 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.43 | 0.43 | 0.14 | -0.07 | -0.01 | 0.16 | -0.29 | -0.48 | -0.09 | -0.22 | 0.14 | 0.29 | 0.17 | 0.21 | -0.01 | 0.47 | -1.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.35 | 0.74 | -5.33% | 6.76% | 53.7% |
| 2 | -0.90 | 0.90 | -2.01% | 3.77% | 29.9% |
| 5 | -0.47 | 0.81 | -1.07% | 2.68% | 21.3% |
| 10 | -0.25 | 0.70 | -0.58% | 1.98% | 15.7% |
| 20 | -0.22 | 0.48 | -0.54% | 1.45% | 11.5% |
| 40 | -0.35 | 0.18 | -0.86% | 1.07% | 8.5% |
| 60 | -0.44 | 0.02 | -1.12% | 0.91% | 7.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | 0.02 | 0.03 | -0.02 | -0.07 | -0.08 | -0.11 | -0.05 | 0.06 | 0.13 | 0.11 | 0.04 | 0.01 | 0.01 | 0.09 | 0.13 | 0.12 | 0.07 | 0.03 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 0.98 | -2.20 | 2.22 | -3.16 | 0.65 | -0.37 |
| 2013 | -0.51 | 0.09 | -3.09 | -0.32 | -6.33 | -0.91 | -1.88 |
| 2014 | -0.74 | -1.27 | -3.10 | -1.95 | -5.62 | -1.24 | -1.82 |
| 2015 | 0.12 | 0.19 | -1.89 | 0.80 | -3.04 | -1.04 | -1.63 |
| 2016 | -0.51 | 0.92 | -1.35 | -0.21 | -4.15 | 2.00 | 1.12 |
| 2017 | 0.04 | 1.64 | -0.99 | 1.37 | -3.17 | 1.48 | 0.50 |
| 2018 | 0.37 | 1.27 | -1.36 | 1.68 | -2.91 | -0.37 | -1.32 |
| 2019 | -0.19 | 0.91 | -1.54 | -0.37 | -4.41 | 2.25 | 1.34 |
| 2020 | 0.21 | 1.89 | 0.99 | 1.97 | 0.47 | 1.27 | 0.85 |
| 2021 | 0.43 | 1.86 | 0.36 | 1.30 | -1.23 | 1.37 | 0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.90

- Top 1% of name-days: 96% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 2.04% against 2.00%).
- Against the market: long side 1.40% a year (Sharpe 0.88), short side 0.59% (Sharpe 0.69; positive = its names lagged the market); long share 70%. Raw: long 9.27%, short -7.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.36% | 0.39 | 0.35 |
| mid | 44% | 0.88% | 0.75 | 0.34 |
| high | 38% | 0.77% | 0.90 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | 0.035% | 1.8% | 1762 |
| UNFI@2004-01-02 | UNFI | -0.031% | -1.5% | 2517 |
| ALLK@2018-07-19 | ALLK | 0.029% | 1.4% | 610 |
| PCR@2004-01-02 | TPC | 0.028% | 1.4% | 2517 |
| CWEI@2004-01-02 |  | -0.027% | -1.3% | 1340 |
| OSG@2004-01-02 | OSG | -0.026% | -1.3% | 210 |
| ICPT@2012-10-11 | ICPT | -0.026% | -1.3% | 2014 |
| XENT@2014-07-24 | XENT | -0.026% | -1.3% | 1616 |
| EROS@2013-11-13 | EROS | -0.026% | -1.3% | 963 |
| CRC@2014-12-01 | CRC | 0.026% | 1.3% | 943 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00164 | 172.2% | 0.2828% | 1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00185 | 145.0% | 0.2682% | 1.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00068 | 295.4% | 0.2015% | 1.0% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00264 | -62.2% | -0.1641% | -0.8% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00168 | 95.9% | 0.1610% | 0.8% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.00217 | 65.4% | 0.1419% | 0.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00127 | 110.5% | 0.1408% | 0.7% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00161 | 83.4% | 0.1345% | 0.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00046 | 281.1% | -0.1295% | -0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00098 | 119.6% | 0.1174% | 0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.74

- Top 1% of name-days: 116% of the gross P&L (14% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 1.65% against 1.68%).
- Against the market: long side 1.21% a year (Sharpe 0.67), short side 0.45% (Sharpe 0.52; positive = its names lagged the market); long share 73%. Raw: long 9.08%, short -7.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.25% | 0.25 | 0.35 |
| mid | 50% | 0.84% | 0.71 | 0.34 |
| high | 35% | 0.60% | 0.68 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WATT@2014-03-28 | WATT | 0.041% | 2.4% | 669 |
| ESPR@2013-06-26 | ESPR | 0.038% | 2.2% | 1762 |
| GPOR@2006-02-28 | GPOR | -0.030% | -1.8% | 1885 |
| TSRO@2012-06-28 |  | 0.029% | 1.7% | 1407 |
| ALLK@2018-07-19 | ALLK | 0.029% | 1.7% | 610 |
| SSYS@2004-01-02 | SSYS | -0.028% | -1.6% | 2517 |
| ITCI@2014-01-31 | ITCI | 0.027% | 1.6% | 1595 |
| OSG@2004-01-02 | OSG | -0.027% | -1.6% | 210 |
| PCG@2004-01-02 | PCG | 0.026% | 1.6% | 2517 |
| CWEI@2004-01-02 |  | -0.026% | -1.5% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00175 | 193.5% | 0.3395% | 2.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00179 | 168.1% | 0.3011% | 1.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00082 | 295.4% | 0.2417% | 1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00143 | 145.0% | 0.2072% | 1.2% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00174 | 110.5% | 0.1920% | 1.1% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00218 | -87.3% | -0.1904% | -1.1% | yes |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00155 | 119.6% | 0.1856% | 1.1% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00217 | 84.4% | 0.1832% | 1.1% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00205 | 83.4% | 0.1712% | 1.0% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00231 | -72.0% | -0.1660% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | -0.02 | -0.11 |

## Trials

Trials in this window, every evaluation counted: **64,402**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
