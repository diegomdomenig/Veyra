# r2_pm10_jump_mom__on_volconf_rank

Overnight jumps on at least 2x normal dollar volume, ranked.

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.11** |
| Sharpe, gross, unsmoothed | -0.15 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.20 / -0.33 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.10 / -0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -460% / 14% / 107% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.35 |
| IC t-stat (Newey-West, 10 lags) | 1.03 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 48% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.42% / -0.19% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | 0.32 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.15 | -0.03 |
| residual Sharpe after momentum and reversal | -0.20 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | 0.31 |
| rank IC x 100 | 0.08 | 0.12 |
| IC t-stat | 1.03 | 1.51 |
| P&L t-stat, gross, unsmoothed | -0.43 | -0.09 |
| Sharpe, gross, best-net half-life | 0.11 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | 0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.50 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.11 | **-0.20** | 0.30 | -0.01 | 0.50 |
| unsmoothed (h0) | -0.15 | -0.33 | 0.19 | -0.04 | 0.30 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.15 | 0.12 | -0.00 | 0.00 | 0.05 | 0.67 | -0.00 | 0.20 | 0.19 | -0.20 | -0.24 | -0.21 | -0.12 | 0.18 | 0.50 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.84 | -0.15 | -1.33% | 0.85% | 6.8% |
| 2 | -0.74 | -0.18 | -1.19% | 0.65% | 5.1% |
| 5 | -0.67 | -0.17 | -1.09% | 0.57% | 4.5% |
| 10 | -0.56 | -0.10 | -0.93% | 0.51% | 4.1% |
| 20 | -0.41 | -0.01 | -0.72% | 0.46% | 3.6% |
| 40 | -0.27 | 0.09 | -0.49% | 0.40% | 3.2% |
| 60 | -0.22 | 0.11 | -0.42% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.07 | 0.08 | 0.07 | 0.07 | 0.07 | 0.08 | 0.09 | 0.06 | 0.05 | 0.05 | 0.05 | 0.07 | 0.08 | 0.08 | 0.07 | 0.07 | 0.09 | 0.10 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | -0.04 | -0.39 | -0.52 | -1.26 | -0.04 | -0.39 |
| 2013 | 0.25 | 1.44 | 1.05 | 1.48 | 0.66 | 1.44 | 1.05 |
| 2014 | 0.12 | -0.62 | -1.00 | 0.18 | -0.62 | -0.62 | -1.00 |
| 2015 | 0.31 | 0.39 | 0.09 | 0.70 | -0.04 | 0.39 | 0.09 |
| 2016 | -0.11 | -2.29 | -2.63 | -1.73 | -2.45 | -2.29 | -2.63 |
| 2017 | 0.23 | 1.01 | 0.69 | 1.01 | 0.13 | 1.01 | 0.69 |
| 2018 | 0.02 | -0.04 | -0.38 | -0.73 | -1.50 | -0.04 | -0.38 |
| 2019 | -0.27 | -0.87 | -1.17 | -0.75 | -1.40 | -0.87 | -1.17 |
| 2020 | -0.32 | -0.47 | -0.75 | -1.43 | -1.97 | -0.47 | -0.75 |
| 2021 | 0.53 | 2.66 | 2.35 | 1.21 | 0.60 | 2.66 | 2.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.11

- Top 1% of name-days: -460% of the gross P&L (14% of the absolute contributions); top 10 names: 107%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.19% against 0.20%).
- Against the market: long side 0.42% a year (Sharpe 0.29), short side -0.19% (Sharpe -0.16; positive = its names lagged the market); long share 177%. Raw: long 8.24%, short -8.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -57% | -0.12% | -0.14 | 0.32 |
| mid | 57% | 0.12% | 0.11 | 0.35 |
| high | 101% | 0.20% | 0.21 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.062% | -30.8% | 2014 |
| GME@2004-01-02 | GME | 0.055% | 27.1% | 2285 |
| FLGT@2016-09-29 | FLGT | 0.044% | 21.6% | 442 |
| OMI@2004-01-02 | OMI | 0.040% | 19.9% | 2367 |
| NVAX@2004-01-02 | NVAX | 0.040% | 19.8% | 985 |
| INHX@2004-06-04 |  | 0.036% | 17.9% | 40 |
| MRNA@2018-12-07 | MRNA | 0.035% | 17.2% | 525 |
| ITCI@2014-01-31 | ITCI | -0.035% | -17.0% | 1595 |
| GNRC@2010-02-11 | GNRC | 0.032% | 15.8% | 2517 |
| VNCE@2013-11-22 | VNCE | 0.031% | 15.2% | 210 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00193 | 281.1% | -0.5426% | -26.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00206 | 199.7% | 0.4113% | 20.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00246 | 140.1% | 0.3451% | 17.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00125 | 170.8% | -0.2129% | -10.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00066 | 295.4% | -0.1963% | -9.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00085 | 193.5% | -0.1638% | -8.1% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00187 | 85.8% | 0.1606% | 7.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00101 | 151.2% | 0.1535% | 7.6% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00240 | 61.9% | 0.1482% | 7.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00113 | 130.0% | -0.1473% | -7.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.15

- Top 1% of name-days: 278% of the gross P&L (13% of the absolute contributions); top 10 names: 53%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -0.27% against -0.23%).
- Against the market: long side 0.17% a year (Sharpe 0.13), short side -0.39% (Sharpe -0.35; positive = its names lagged the market); long share -78%. Raw: long 8.00%, short -8.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -58% | 0.13% | 0.19 | 0.30 |
| mid | 26% | -0.06% | -0.07 | 0.35 |
| high | 132% | -0.31% | -0.36 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.051% | -21.9% | 2285 |
| SFIX@2017-11-17 | SFIX | -0.043% | 18.5% | 796 |
| PBYI@2012-10-19 | PBYI | -0.042% | 18.1% | 1972 |
| TDSC@2004-01-02 | DDD | 0.039% | -17.0% | 2434 |
| VSTO@2015-02-10 | VSTO | -0.034% | 14.7% | 1491 |
| APA@2004-01-02 | APA | -0.032% | 14.0% | 2496 |
| ICPT@2004-01-02 | ICPT | -0.031% | 13.6% | 2014 |
| TWTR@2013-11-07 | TWTR | -0.029% | 12.7% | 1803 |
| PCG@2004-01-02 | PCG | -0.028% | 12.0% | 2517 |
| IRTC@2016-10-20 | IRTC | 0.027% | -11.8% | 1048 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00114 | 295.4% | -0.3371% | 14.6% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00107 | 281.1% | -0.2997% | 13.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00121 | 199.7% | 0.2415% | -10.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00154 | 140.1% | 0.2151% | -9.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00105 | 170.8% | -0.1787% | 7.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00112 | 151.2% | 0.1696% | -7.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00162 | 103.9% | 0.1685% | -7.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00097 | 130.4% | -0.1265% | 5.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00063 | 193.5% | 0.1219% | -5.3% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00140 | 85.8% | 0.1198% | -5.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.13 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **828**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
