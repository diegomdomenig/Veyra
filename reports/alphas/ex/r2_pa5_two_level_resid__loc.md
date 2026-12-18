# r2_pa5_two_level_resid__loc

The local leg alone: the 5-session sum of gamma x the cluster's leave-one-out PCA residual over sd (theme continuation).

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.12** |
| Sharpe, gross, unsmoothed | -0.70 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.14 / -0.33 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.14 / -0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 162% / 18% / 20% |
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.93 |
| IC t-stat (Newey-West, 10 lags) | -2.93 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0021 / -2.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.92 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.98 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.98 |
| Sharpe, net, traded one session later | -0.97 |
| Sharpe, net of the cost model ($100M) | -2.51 |
| annual return, net of 5 bps | -1.63% |
| daily turnover | 9.4% |
| cost-model cost a year | 3.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.21% / -0.01% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.12 | -0.19 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.70 | -0.84 |
| residual Sharpe after momentum and reversal | -0.14 | -0.05 |
| Sharpe, gross, returns clipped at ±30% | -0.14 | -0.19 |
| rank IC x 100 | -0.21 | -0.25 |
| IC t-stat | -2.93 | -3.10 |
| P&L t-stat, gross, unsmoothed | -1.92 | -2.14 |
| Sharpe, gross, best-net half-life | -0.12 | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.98 | -0.93 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.12 | **-0.14** | 0.10 | -0.06 | 0.10 |
| unsmoothed (h0) | -0.70 | -0.33 | -0.02 | -0.21 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.10 | 0.07 | 0.00 | -0.03 | -0.14 | 0.26 | 0.08 | 0.12 | 0.11 | -0.11 | -0.16 | -0.10 | -0.12 | 0.08 | 0.12 | -0.92 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.72 | -0.70 | -8.92% | 7.58% | 60.2% |
| 2 | -3.21 | -0.38 | -5.12% | 4.26% | 33.8% |
| 5 | -2.29 | -0.21 | -3.66% | 3.07% | 24.4% |
| 10 | -1.91 | -0.28 | -3.02% | 2.33% | 18.5% |
| 20 | -1.57 | -0.32 | -2.53% | 1.76% | 14.0% |
| 40 | -1.13 | -0.16 | -1.87% | 1.36% | 10.8% |
| 60 | -0.98 | -0.12 | -1.63% | 1.18% | 9.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.21 | -0.20 | -0.09 | -0.04 | -0.07 | -0.03 | -0.04 | -0.02 | 0.05 | 0.08 | 0.13 | 0.13 | 0.13 | 0.02 | 0.02 | -0.06 | -0.08 | -0.15 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 2.37 | 1.22 | -0.92 | -7.53 | 2.37 | 1.22 |
| 2013 | -0.17 | 0.52 | -0.69 | -1.34 | -8.75 | 0.52 | -0.69 |
| 2014 | 0.10 | -1.27 | -2.15 | 0.29 | -5.44 | -1.27 | -2.15 |
| 2015 | -0.02 | 0.75 | -0.14 | 0.73 | -5.58 | 0.75 | -0.14 |
| 2016 | -0.26 | 0.49 | -0.49 | -1.03 | -6.02 | 0.49 | -0.49 |
| 2017 | -0.49 | -0.89 | -1.89 | -1.01 | -7.32 | -0.89 | -1.89 |
| 2018 | -0.23 | 0.22 | -0.65 | -0.92 | -6.82 | 0.22 | -0.65 |
| 2019 | -0.15 | -0.55 | -1.41 | -0.56 | -6.78 | -0.55 | -1.41 |
| 2020 | -0.43 | -0.22 | -0.84 | -1.46 | -4.29 | -0.22 | -0.84 |
| 2021 | -0.39 | -1.61 | -2.31 | -0.42 | -5.25 | -1.61 | -2.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.12

- Top 1% of name-days: 162% of the gross P&L (18% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.22% against -0.20%).
- Against the market: long side -0.21% a year (Sharpe -0.18), short side -0.01% (Sharpe -0.01; positive = its names lagged the market); long share 97%. Raw: long 7.66%, short -7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -386% | 0.79% | 0.78 | 0.36 |
| mid | 260% | -0.53% | -0.53 | 0.34 |
| high | 227% | -0.46% | -0.56 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.080% | 39.0% | 1848 |
| AVII@2004-01-02 | SRPT | 0.072% | -35.2% | 1649 |
| SIG@2004-11-16 | SIG | -0.061% | 29.9% | 2495 |
| XLRN@2013-09-19 |  | -0.059% | 28.8% | 1563 |
| IVC@2004-01-02 | IVC | -0.056% | 27.1% | 1453 |
| VNCE@2013-11-22 | VNCE | 0.053% | -25.7% | 85 |
| UBNT@2011-10-14 | UI | -0.046% | 22.5% | 2018 |
| XRTX@2004-06-24 |  | 0.046% | -22.5% | 566 |
| TWOU@2014-03-28 | TWOU | 0.046% | -22.4% | 1386 |
| LTD@2004-01-02 |  | 0.045% | -21.9% | 2204 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00277 | 295.4% | -0.8172% | 39.9% |  |
| 2015-05-20 | AVII@2004-01-02 | SRPT | 0.00750 | 60.2% | 0.4514% | -22.1% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00544 | 69.6% | 0.3790% | -18.5% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | -0.00467 | 67.1% | -0.3136% | 15.3% |  |
| 2020-01-28 | XLRN@2013-09-19 | XLRN | -0.00557 | 50.2% | -0.2796% | 13.7% |  |
| 2016-06-28 | RGLS@2012-10-04 | RGLS | -0.00560 | -49.3% | 0.2763% | -13.5% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | -0.00399 | -67.2% | 0.2683% | -13.1% |  |
| 2021-09-09 | GEVO@2011-02-09 | GEVO | 0.00690 | 37.1% | 0.2562% | -12.5% |  |
| 2015-07-21 | LOCK@2012-10-03 | LOCK | -0.00513 | -49.3% | 0.2527% | -12.3% |  |
| 2016-11-30 | CRC@2014-12-01 | CRC | -0.00560 | 44.4% | -0.2485% | 12.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.70

- Top 1% of name-days: 27% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe -0.72 (return a year -1.10% against -1.09%).
- Against the market: long side -0.79% a year (Sharpe -0.78), short side -0.30% (Sharpe -0.30; positive = its names lagged the market); long share 72%. Raw: long 7.09%, short -8.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | -0.12% | -0.15 | 0.30 |
| mid | 50% | -0.54% | -0.64 | 0.33 |
| high | 39% | -0.42% | -0.48 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OII@2004-01-02 | OII | -0.040% | 3.7% | 2038 |
| EXPE@2005-08-09 | EXPE | -0.038% | 3.5% | 2225 |
| CCMP@2004-01-02 | CCMP | -0.035% | 3.2% | 1958 |
| HIBB@2004-01-02 | HIBB | 0.033% | -3.0% | 1972 |
| MOH@2004-01-02 | MOH | -0.033% | 3.0% | 2483 |
| WATT@2014-03-28 | WATT | 0.033% | -3.0% | 254 |
| PBYI@2012-10-19 | PBYI | 0.032% | -3.0% | 1288 |
| TLRY@2018-07-19 | TLRY | 0.031% | -2.9% | 440 |
| IGT@2004-01-02 | IGT | 0.031% | -2.8% | 2294 |
| VNDA@2006-04-12 | VNDA | -0.030% | 2.8% | 1183 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00114 | 230.9% | 0.2643% | -2.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00132 | 170.8% | 0.2248% | -2.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00133 | 168.1% | 0.2232% | -2.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00137 | 146.0% | -0.2000% | 1.8% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00183 | 87.0% | -0.1591% | 1.5% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00147 | 108.3% | -0.1588% | 1.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00164 | 95.1% | -0.1556% | 1.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00126 | 112.2% | -0.1409% | 1.3% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00149 | 89.7% | 0.1340% | -1.2% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00149 | 78.7% | -0.1171% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | -0.15 | -0.28 |

## Trials

Trials in this window, every evaluation counted: **5,420**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
