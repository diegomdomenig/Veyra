# r2_ps42_extreme_day_info_split__1530_rec

__1530 with info = 1 on a recurring date (a |z| > 3 day within +-3 sessions of 63, 126, 189 or 252 sessions before: earnings-like cadence).

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.40 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.46 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 23% / 42% / 47% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.79 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.65 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.79 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.46% / -0.06% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.50 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.21 | 0.39 |
| residual Sharpe after momentum and reversal | 0.40 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.50 |
| rank IC x 100 | 0.04 | 0.07 |
| IC t-stat | 0.79 | 1.19 |
| P&L t-stat, gross, unsmoothed | 0.65 | 1.23 |
| Sharpe, gross, best-net half-life | 0.22 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | 0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.29 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.44 | **0.40** | 0.13 | -0.02 | 0.02 |
| unsmoothed (h0) | 0.21 | 0.20 | 0.13 | -0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.06 | 0.05 | 0.00 | 0.02 | 0.00 | 0.49 | -0.13 | 0.17 | 0.16 | -0.18 | -0.13 | -0.06 | -0.10 | 0.11 | 0.29 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.36 | 0.21 | -8.38% | 9.45% | 75.0% |
| 2 | -0.79 | 0.44 | -3.04% | 4.50% | 35.7% |
| 5 | -0.66 | 0.36 | -1.80% | 2.53% | 20.1% |
| 10 | -0.73 | 0.13 | -1.49% | 1.52% | 12.0% |
| 20 | -0.64 | 0.04 | -1.11% | 0.94% | 7.4% |
| 40 | -0.37 | 0.15 | -0.63% | 0.64% | 5.1% |
| 60 | -0.24 | 0.22 | -0.42% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.02 | 0.05 | 0.10 | 0.10 | 0.14 | 0.06 | 0.09 | 0.04 | 0.06 | 0.08 | 0.13 | 0.14 | 0.12 | 0.07 | 0.00 | -0.09 | -0.09 | -0.02 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | -0.83 | -2.17 | -0.38 | -2.30 | -0.37 | -0.90 |
| 2013 | 0.29 | 2.37 | 0.35 | 2.85 | 0.47 | 0.74 | 0.12 |
| 2014 | -0.10 | 1.61 | -0.16 | 0.86 | -1.28 | 0.56 | 0.01 |
| 2015 | 0.03 | 0.19 | -1.27 | 0.07 | -1.51 | 1.13 | 0.60 |
| 2016 | -0.09 | -0.83 | -1.97 | -1.33 | -2.86 | -1.07 | -1.62 |
| 2017 | 0.24 | 0.25 | -1.11 | 0.19 | -1.13 | 0.35 | -0.10 |
| 2018 | -0.29 | -0.83 | -2.41 | -1.61 | -3.62 | 1.00 | 0.53 |
| 2019 | -0.14 | 1.21 | -0.09 | 0.25 | -1.48 | -0.83 | -1.25 |
| 2020 | 0.27 | 1.26 | 0.52 | 1.42 | 0.35 | -0.43 | -0.79 |
| 2021 | 0.28 | 0.50 | -0.48 | 0.10 | -1.25 | 1.41 | 1.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.44

- Top 1% of name-days: 23% of the gross P&L (42% of the absolute contributions); top 10 names: 47%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.71% against 1.71%).
- Against the market: long side -0.14% a year (Sharpe -0.04), short side 1.86% (Sharpe 0.58; positive = its names lagged the market); long share -8%. Raw: long 7.91%, short -6.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.75% | 0.31 | 0.33 |
| mid | 14% | 0.25% | 0.10 | 0.34 |
| high | 42% | 0.71% | 0.38 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.235% | 13.7% | 739 |
| WVE@2015-11-11 | WVE | 0.230% | 13.4% | 476 |
| CYRX@2015-07-24 | CYRX | 0.206% | 12.1% | 502 |
| GME@2004-01-02 | GME | -0.166% | -9.7% | 2186 |
| EDIT@2016-02-03 | EDIT | 0.159% | 9.3% | 1060 |
| PRVB@2018-07-24 | PRVB | -0.150% | -8.7% | 270 |
| RTRX@2014-01-10 | TVTX | 0.144% | 8.4% | 1591 |
| OSG@2004-01-02 | OSG | 0.144% | 8.4% | 210 |
| MVIS@2004-01-02 | MVIS | -0.130% | -7.6% | 191 |
| CONN@2004-01-02 | CONN | 0.127% | 7.4% | 1924 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-05-28 | PRVB@2018-07-24 | PRVB | 0.04807 | -28.7% | -1.3817% | -8.1% |  |
| 2020-08-26 | CYRX@2015-07-24 | CYRX | 0.04122 | 27.9% | 1.1519% | 6.7% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.01495 | 73.9% | 1.1039% | 6.5% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.01912 | 57.0% | 1.0899% | 6.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.01157 | 87.0% | -1.0063% | -5.9% |  |
| 2020-06-03 | NTLA@2016-05-06 | NTLA | 0.09668 | 10.2% | 0.9878% | 5.8% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.01432 | 65.4% | -0.9365% | -5.5% |  |
| 2020-06-08 | MYOV@2016-10-27 | MYOV | 0.08659 | 10.5% | 0.9131% | 5.3% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | 0.02167 | -38.4% | -0.8321% | -4.9% |  |
| 2020-10-05 | EIDX@2018-06-20 | EIDX | 0.02000 | 41.6% | 0.8315% | 4.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.21

- Top 1% of name-days: 63% of the gross P&L (17% of the absolute contributions); top 10 names: 63%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 1.50% against 1.31%).
- Against the market: long side -2.22% a year (Sharpe -0.45), short side 3.54% (Sharpe 0.75; positive = its names lagged the market); long share -168%. Raw: long 5.13%, short -3.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.44% | 0.11 | 0.33 |
| mid | -52% | -0.69% | -0.17 | 0.33 |
| high | 119% | 1.56% | 0.54 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.407% | 31.1% | 59 |
| CYRX@2015-07-24 | CYRX | 0.350% | 26.7% | 44 |
| WVE@2015-11-11 | WVE | 0.292% | 22.3% | 65 |
| EDIT@2016-02-03 | EDIT | 0.244% | 18.6% | 96 |
| AUPH@2014-09-02 | AUPH | -0.233% | -17.8% | 63 |
| PTLA@2013-05-22 | PTLA | -0.231% | -17.6% | 117 |
| PRVB@2018-07-24 | PRVB | -0.212% | -16.2% | 34 |
| RTRX@2014-01-10 | TVTX | 0.208% | 15.9% | 124 |
| ESPR@2013-06-26 | ESPR | -0.201% | -15.3% | 177 |
| BLNK@2018-02-14 | BLNK | 0.200% | 15.2% | 20 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-29 | WATT@2014-03-28 | WATT | 0.07691 | -38.4% | -2.9525% | -22.6% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.03726 | 73.9% | 2.7519% | 21.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.02097 | 99.8% | -2.0926% | -16.0% |  |
| 2020-08-26 | CYRX@2015-07-24 | CYRX | 0.07263 | 27.9% | 2.0295% | 15.5% |  |
| 2021-05-28 | PRVB@2018-07-24 | PRVB | 0.06853 | -28.7% | -1.9701% | -15.1% |  |
| 2017-12-28 | WATT@2014-03-28 | WATT | 0.05125 | 33.2% | 1.7017% | 13.0% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.02230 | 74.1% | -1.6537% | -12.6% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.02851 | 57.0% | 1.6248% | 12.4% |  |
| 2021-05-20 | LBIO@2015-02-26 | IOVA | -0.10019 | 14.8% | -1.4848% | -11.3% |  |
| 2020-07-23 | AUPH@2014-09-02 | AUPH | 0.08544 | -16.3% | -1.3897% | -10.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.01 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **36,598**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
