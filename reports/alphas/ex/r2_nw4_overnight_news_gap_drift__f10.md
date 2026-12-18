# r2_nw4_overnight_news_gap_drift__f10

As main (held 3) with sessions live from 10 event names (the 30 floor leaves the main live on a quarter of sessions).

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.03** |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.03 / -0.21 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.15 / -0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -235% / 54% / -500% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.75 |
| IC t-stat (Newey-West, 10 lags) | -2.31 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0081 / -1.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.72 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.54 |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -1.18 |
| annual return, net of 5 bps | -1.23% |
| daily turnover | 5.1% |
| cost-model cost a year | 3.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.13% / -0.16% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.03 | 0.09 |
| best-gross half-life | 5 | 60 |
| Sharpe, gross, unsmoothed | -0.22 | -0.07 |
| residual Sharpe after momentum and reversal | -0.03 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | -0.15 | 0.02 |
| rank IC x 100 | -0.11 | -0.07 |
| IC t-stat | -2.31 | -1.51 |
| P&L t-stat, gross, unsmoothed | -0.72 | -0.21 |
| Sharpe, gross, best-net half-life | -0.11 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 | -0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.03 | **-0.03** | 0.06 | -0.04 | 0.00 |
| unsmoothed (h0) | -0.22 | -0.21 | 0.03 | -0.09 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.07 | 0.04 | 0.00 | 0.00 | 0.10 | 0.12 | -0.03 | 0.04 | 0.04 | -0.04 | -0.04 | -0.01 | -0.01 | 0.03 | 0.04 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.06 | -0.22 | -12.08% | 9.38% | 74.4% |
| 2 | -0.74 | -0.13 | -6.98% | 5.55% | 44.1% |
| 5 | -0.54 | -0.03 | -3.39% | 2.93% | 23.2% |
| 10 | -0.48 | -0.05 | -2.24% | 1.74% | 13.8% |
| 20 | -0.41 | -0.05 | -1.52% | 1.08% | 8.5% |
| 40 | -0.41 | -0.09 | -1.29% | 0.75% | 5.9% |
| 60 | -0.41 | -0.11 | -1.23% | 0.65% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | 0.00 | -0.00 | -0.05 | 0.04 | 0.03 | -0.02 | -0.05 | -0.02 | -0.02 | 0.01 | 0.03 | 0.06 | 0.02 | -0.01 | -0.08 | 0.08 | -0.05 | -0.08 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | -0.88 | -1.52 | -0.97 | -1.99 | -1.04 | -1.44 |
| 2013 | -0.00 | 1.51 | 0.90 | 0.69 | -0.42 | 1.63 | 1.27 |
| 2014 | -0.34 | -1.69 | -2.32 | -1.16 | -2.31 | -0.96 | -1.20 |
| 2015 | -0.19 | 0.10 | -0.48 | -0.32 | -1.17 | 0.33 | 0.01 |
| 2016 | -0.33 | -0.92 | -1.38 | -1.19 | -1.84 | -0.98 | -1.32 |
| 2017 | 0.02 | 1.58 | 1.15 | 1.07 | 0.28 | 1.79 | 1.51 |
| 2018 | -0.17 | -0.66 | -1.16 | -1.08 | -1.98 | -0.94 | -1.26 |
| 2019 | -0.07 | 0.20 | -0.17 | 1.08 | 0.30 | -0.69 | -0.97 |
| 2020 | -0.05 | 0.46 | 0.02 | 0.64 | 0.02 | -0.69 | -0.98 |
| 2021 | 0.02 | -0.51 | -1.04 | -0.23 | -1.02 | 0.78 | 0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.03

- Top 1% of name-days: -235% of the gross P&L (54% of the absolute contributions); top 10 names: -500%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -0.90% against -0.21%).
- Against the market: long side -0.76% a year (Sharpe -0.14), short side 0.54% (Sharpe 0.09; positive = its names lagged the market); long share 346%. Raw: long 7.06%, short -7.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -870% | 1.87% | 0.47 | 0.26 |
| mid | 307% | -0.66% | -0.15 | 0.35 |
| high | 663% | -1.42% | -0.42 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.757% | -352.4% | 796 |
| ARIA@2004-01-02 |  | 0.528% | -245.8% | 1232 |
| AVII@2004-01-02 | SRPT | -0.388% | 180.9% | 2202 |
| ACOR@2006-02-10 | ACOR | -0.322% | 150.1% | 1929 |
| ALNY@2004-05-28 | ALNY | -0.279% | 130.0% | 2490 |
| MCRB@2015-06-26 | MCRB | 0.263% | -122.4% | 518 |
| ARRY@2004-01-02 |  | 0.255% | -118.9% | 644 |
| KPTI@2013-11-06 | KPTI | 0.255% | -118.7% | 1515 |
| NLNK@2011-11-11 | NLNK | 0.251% | -117.0% | 920 |
| NVAX@2004-01-02 | NVAX | -0.245% | 114.1% | 902 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.07626 | 57.0% | 4.3464% | -202.7% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | -0.06045 | 45.9% | -2.7749% | 129.4% |  |
| 2017-06-08 | NLNK@2011-11-11 | NLNK | -0.05649 | -41.2% | 2.3300% | -108.7% |  |
| 2019-08-02 | ACOR@2006-02-10 | ACOR | 0.04345 | -48.9% | -2.1258% | 99.1% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.04562 | -44.4% | 2.0278% | -94.6% |  |
| 2017-06-30 | CARA@2014-01-31 | CARA | 0.04782 | -39.7% | -1.8971% | 88.5% |  |
| 2021-02-12 | PRTA@2012-12-21 | PRTA | 0.04122 | 45.5% | 1.8771% | -87.5% |  |
| 2016-02-26 | PTCT@2013-06-20 | PTCT | -0.06371 | -29.4% | 1.8742% | -87.4% |  |
| 2012-07-16 | ALNY@2004-05-28 | ALNY | 0.03474 | 53.0% | 1.8422% | -85.9% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | -0.04040 | 43.1% | -1.7401% | 81.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.22

- Top 1% of name-days: 126% of the gross P&L (14% of the absolute contributions); top 10 names: 49%.
- Returns clipped at ±30%: gross Sharpe -0.21 (return a year -2.25% against -2.55%).
- Against the market: long side -3.77% a year (Sharpe -0.46), short side 1.17% (Sharpe 0.13; positive = its names lagged the market); long share 145%. Raw: long 1.20%, short -3.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -109% | 2.79% | 0.41 | 0.15 |
| mid | 87% | -2.22% | -0.28 | 0.20 |
| high | 122% | -3.12% | -0.54 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.941% | 36.8% | 103 |
| NLNK@2011-11-11 | NLNK | 0.802% | -31.4% | 16 |
| ESPR@2013-06-26 | ESPR | -0.705% | 27.6% | 20 |
| OMER@2009-10-08 | OMER | 0.590% | -23.1% | 55 |
| ONXX@2004-01-02 | ONXX | -0.558% | 21.9% | 12 |
| GBT@2015-08-12 | GBT | -0.455% | 17.8% | 30 |
| MRO@2004-01-02 | MRO | 0.443% | -17.3% | 13 |
| NABI@2004-01-02 | VXRT | 0.436% | -17.1% | 15 |
| DXC@2017-04-03 | DXC | -0.435% | 17.0% | 11 |
| RVNC@2014-02-06 | RVNC | -0.428% | 16.8% | 35 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-22 | AVII@2004-01-02 | SRPT | -0.17699 | 35.7% | -6.3120% | 24.7% |  |
| 2016-02-26 | PTCT@2013-06-20 | PTCT | -0.18498 | -29.4% | 5.4415% | -21.3% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.07308 | 72.0% | 5.2637% | -20.6% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | -0.12079 | 43.1% | -5.2023% | 20.4% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.06215 | 73.9% | -4.5902% | 18.0% |  |
| 2017-06-08 | NLNK@2011-11-11 | NLNK | -0.10205 | -41.2% | 4.2088% | -16.5% |  |
| 2015-09-30 | ESPR@2013-06-26 | ESPR | -0.13513 | 28.7% | -3.8778% | 15.2% |  |
| 2020-06-05 | NMIH@2013-11-08 | NMIH | 0.26232 | 14.4% | 3.7749% | -14.8% |  |
| 2021-10-18 | RVNC@2014-02-06 | RVNC | 0.08949 | -39.2% | -3.5070% | 13.7% |  |
| 2017-11-07 | KERX@2004-01-02 | KERX | 0.18569 | -17.3% | -3.2191% | 12.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.18 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **43,248**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
