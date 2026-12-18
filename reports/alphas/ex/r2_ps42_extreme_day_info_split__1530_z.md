# r2_ps42_extreme_day_info_split__1530_z

__1530 with the winsorised z transform (sizes by the event value).

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.05 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.46 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -23% / 15% / 17% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.23 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.45 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 0.14% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.98% / -0.03% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.54 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.15 | 0.14 |
| residual Sharpe after momentum and reversal | -0.05 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.58 |
| rank IC x 100 | 0.07 | 0.09 |
| IC t-stat | 1.23 | 1.21 |
| P&L t-stat, gross, unsmoothed | 0.45 | 0.43 |
| Sharpe, gross, best-net half-life | 0.41 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.34 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.41 | **-0.05** | 0.13 | 0.27 | 0.27 |
| unsmoothed (h0) | 0.15 | -0.08 | 0.17 | 0.48 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.10 | 0.07 | -0.09 | 0.05 | 0.16 | 0.27 | -0.46 | 0.16 | 0.04 | -0.08 | 0.03 | 0.08 | 0.01 | 0.12 | 0.34 | -0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.23 | 0.15 | -9.36% | 10.23% | 81.2% |
| 2 | -0.94 | 0.05 | -4.64% | 4.65% | 36.9% |
| 5 | -0.75 | 0.03 | -2.71% | 2.57% | 20.4% |
| 10 | -0.51 | 0.10 | -1.47% | 1.52% | 12.1% |
| 20 | -0.21 | 0.25 | -0.53% | 0.93% | 7.4% |
| 40 | -0.01 | 0.37 | -0.01% | 0.62% | 4.9% |
| 60 | 0.06 | 0.41 | 0.14% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.08 | 0.08 | 0.11 | 0.09 | 0.11 | 0.03 | 0.08 | 0.09 | 0.05 | 0.07 | 0.07 | 0.04 | 0.06 | 0.04 | -0.00 | -0.01 | -0.01 | -0.03 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | 0.42 | -0.17 | 0.15 | -1.77 | 0.42 | -0.17 |
| 2013 | 0.29 | 0.53 | -0.12 | 3.91 | 1.70 | 0.53 | -0.12 |
| 2014 | 0.05 | -0.66 | -1.22 | 0.37 | -1.59 | -0.66 | -1.22 |
| 2015 | 0.05 | 0.19 | -0.35 | -1.36 | -3.00 | 0.19 | -0.35 |
| 2016 | -0.21 | -0.04 | -0.55 | -0.24 | -1.73 | -0.04 | -0.55 |
| 2017 | 0.13 | 1.43 | 0.96 | 0.29 | -1.04 | 1.43 | 0.96 |
| 2018 | 0.07 | 0.79 | 0.30 | -1.24 | -2.98 | 0.79 | 0.30 |
| 2019 | -0.08 | -0.56 | -1.02 | -0.99 | -2.58 | -0.56 | -1.02 |
| 2020 | 0.31 | 0.64 | 0.48 | 1.23 | 0.43 | 0.64 | 0.48 |
| 2021 | 0.24 | 1.25 | 0.89 | -0.23 | -1.19 | 1.25 | 0.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.41

- Top 1% of name-days: -23% of the gross P&L (15% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.98% against 0.91%).
- Against the market: long side 0.98% a year (Sharpe 0.68), short side -0.03% (Sharpe -0.03; positive = its names lagged the market); long share 104%. Raw: long 8.82%, short -7.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.02% | 0.02 | 0.32 |
| mid | 44% | 0.40% | 0.36 | 0.35 |
| high | 54% | 0.49% | 0.54 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BNFT@2013-09-18 | BNFT | 0.055% | 6.1% | 1424 |
| GME@2004-01-02 | GME | -0.053% | -5.9% | 2236 |
| AVII@2004-01-02 | SRPT | -0.048% | -5.3% | 2250 |
| HIBB@2004-01-02 | HIBB | 0.044% | 4.9% | 2517 |
| HUBS@2014-10-09 | HUBS | 0.043% | 4.8% | 1495 |
| MRNA@2018-12-07 | MRNA | 0.040% | 4.4% | 479 |
| TSLA@2010-06-29 | TSLA | 0.040% | 4.4% | 2517 |
| BOOT@2014-10-30 | BOOT | 0.034% | 3.7% | 1337 |
| WFR@2004-01-02 | SUNE | -0.033% | -3.7% | 619 |
| FLDM@2011-02-10 | FLDM | 0.033% | 3.7% | 681 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00316 | 134.8% | -0.4258% | -4.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00159 | 170.8% | -0.2710% | -3.0% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00335 | 78.6% | -0.2636% | -2.9% |  |
| 2016-02-24 | BNFT@2013-09-18 | BNFT | 0.01215 | 20.5% | 0.2489% | 2.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00255 | 92.7% | -0.2368% | -2.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00274 | 74.6% | -0.2046% | -2.3% |  |
| 2016-02-10 | BNFT@2013-09-18 | BNFT | 0.01708 | 10.9% | 0.1854% | 2.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00145 | 124.5% | 0.1804% | 2.0% |  |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | -0.00273 | -60.9% | 0.1659% | 1.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00136 | 120.1% | -0.1636% | -1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.15

- Top 1% of name-days: 53% of the gross P&L (19% of the absolute contributions); top 10 names: -205%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 1.97% against 1.11%).
- Against the market: long side -2.04% a year (Sharpe -0.37), short side 3.15% (Sharpe 0.55; positive = its names lagged the market); long share -184%. Raw: long 5.34%, short -4.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 0.79% | 0.19 | 0.32 |
| mid | 12% | 0.13% | 0.03 | 0.34 |
| high | 16% | 0.18% | 0.05 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.840% | -75.8% | 144 |
| ESPR@2013-06-26 | ESPR | -0.391% | -35.3% | 172 |
| HRTX@2014-01-23 | HRTX | -0.297% | -26.8% | 132 |
| SAGE@2014-07-18 | SAGE | -0.274% | -24.7% | 133 |
| THRX@2004-10-05 | INVA | -0.255% | -23.0% | 205 |
| BBIO@2019-06-27 | BBIO | -0.246% | -22.2% | 15 |
| GLNG@2004-01-02 | GLNG | 0.237% | 21.4% | 225 |
| NTLA@2016-05-06 | NTLA | 0.223% | 20.2% | 94 |
| PRVB@2018-07-24 | PRVB | -0.219% | -19.7% | 25 |
| IMMU@2004-01-02 | IMMU | -0.217% | -19.5% | 75 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.03178 | 134.8% | -4.2857% | -38.7% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.03879 | 74.1% | -2.8763% | -26.0% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | 0.07291 | -38.4% | -2.7990% | -25.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.02502 | 99.8% | -2.4967% | -22.6% |  |
| 2017-12-28 | WATT@2014-03-28 | WATT | 0.07366 | 33.2% | 2.4461% | 22.1% |  |
| 2021-05-28 | PRVB@2018-07-24 | PRVB | 0.08011 | -28.7% | -2.3028% | -20.8% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.02676 | 73.9% | 1.9767% | 17.9% |  |
| 2015-12-01 | BLOX@2012-04-20 | BLOX | -0.08393 | 22.0% | -1.8471% | -16.7% |  |
| 2021-12-28 | BBIO@2019-06-27 | BBIO | -0.09644 | 18.0% | -1.7372% | -15.7% |  |
| 2020-12-15 | ARVN@2018-09-27 | ARVN | 0.06254 | 27.2% | 1.7001% | 15.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.11 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **36,780**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
