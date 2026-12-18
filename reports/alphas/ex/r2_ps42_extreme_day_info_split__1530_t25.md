# r2_ps42_extreme_day_info_split__1530_t25

__1530 with event threshold |z| > 2.5.

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.36** |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.12 / -0.57 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.46 / -0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -60% / 13% / -13% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.50 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.45 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -0.04% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / 0.24% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.44 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.14 | -0.17 |
| residual Sharpe after momentum and reversal | -0.12 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.49 |
| rank IC x 100 | 0.03 | 0.05 |
| IC t-stat | 0.50 | 0.61 |
| P&L t-stat, gross, unsmoothed | -0.45 | -0.51 |
| Sharpe, gross, best-net half-life | 0.36 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | 0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.38 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.36 | **-0.12** | 0.07 | 0.30 | 0.29 |
| unsmoothed (h0) | -0.14 | -0.57 | 0.13 | 0.56 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.18 | 0.08 | -0.11 | 0.05 | 0.21 | 0.16 | -0.52 | 0.14 | -0.04 | -0.03 | 0.08 | 0.11 | 0.06 | 0.13 | 0.38 | -1.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.04 | -0.14 | -10.32% | 9.34% | 74.1% |
| 2 | -1.15 | 0.10 | -4.42% | 4.55% | 36.1% |
| 5 | -0.82 | 0.10 | -2.54% | 2.61% | 20.7% |
| 10 | -0.55 | 0.15 | -1.47% | 1.61% | 12.8% |
| 20 | -0.27 | 0.24 | -0.67% | 1.01% | 8.0% |
| 40 | -0.08 | 0.34 | -0.18% | 0.68% | 5.4% |
| 60 | -0.02 | 0.36 | -0.04% | 0.57% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.05 | 0.11 | 0.09 | 0.06 | 0.10 | 0.05 | 0.06 | 0.03 | 0.02 | 0.05 | 0.11 | 0.03 | -0.01 | 0.04 | 0.05 | 0.01 | -0.04 | -0.03 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.30 | 0.18 | -0.59 | -1.66 | -4.50 | 0.18 | -0.59 |
| 2013 | 0.30 | 0.08 | -0.73 | 2.53 | -0.96 | 0.08 | -0.73 |
| 2014 | -0.07 | -1.15 | -1.72 | 0.41 | -2.22 | -1.15 | -1.72 |
| 2015 | -0.06 | 0.46 | -0.12 | -1.18 | -3.45 | 0.46 | -0.12 |
| 2016 | 0.04 | 0.12 | -0.47 | -0.00 | -2.00 | 0.12 | -0.47 |
| 2017 | 0.09 | 1.65 | 1.01 | 0.16 | -2.12 | 1.65 | 1.01 |
| 2018 | 0.27 | 1.25 | 0.59 | -0.39 | -2.99 | 1.25 | 0.59 |
| 2019 | -0.33 | -0.39 | -1.00 | -1.48 | -3.38 | -0.39 | -1.00 |
| 2020 | 0.30 | 0.49 | 0.31 | 0.93 | -0.11 | 0.49 | 0.31 |
| 2021 | 0.11 | 1.40 | 0.96 | -0.94 | -2.54 | 1.40 | 0.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.36

- Top 1% of name-days: -60% of the gross P&L (13% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.95% against 0.79%).
- Against the market: long side 0.57% a year (Sharpe 0.45), short side 0.24% (Sharpe 0.20; positive = its names lagged the market); long share 70%. Raw: long 8.42%, short -7.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.07% | 0.07 | 0.32 |
| mid | 47% | 0.37% | 0.35 | 0.34 |
| high | 44% | 0.35% | 0.40 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.066% | -8.3% | 2249 |
| BNFT@2013-09-18 | BNFT | 0.038% | 4.9% | 1424 |
| HIBB@2004-01-02 | HIBB | 0.038% | 4.8% | 2517 |
| PBYI@2012-10-19 | PBYI | -0.037% | -4.7% | 1886 |
| BTE@2006-03-27 | BTE | -0.035% | -4.5% | 943 |
| MNK@2013-07-01 | MNK | -0.035% | -4.5% | 1266 |
| ITMN@2004-01-02 |  | -0.035% | -4.4% | 691 |
| NVAX@2004-01-02 | NVAX | 0.031% | 3.9% | 829 |
| ENDP@2004-01-02 | ENDP | -0.031% | -3.9% | 1891 |
| MRNA@2018-12-07 | MRNA | 0.029% | 3.7% | 487 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00186 | 170.8% | -0.3174% | -4.0% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00305 | 95.9% | 0.2923% | 3.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00205 | 134.8% | -0.2758% | -3.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00093 | 295.4% | -0.2750% | -3.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00171 | 120.1% | -0.2056% | -2.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00088 | 230.9% | -0.2036% | -2.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00162 | 121.7% | 0.1969% | 2.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00196 | 92.7% | -0.1815% | -2.3% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00210 | 78.6% | -0.1648% | -2.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00193 | 74.6% | -0.1439% | -1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.14

- Top 1% of name-days: 248% of the gross P&L (16% of the absolute contributions); top 10 names: 49%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.67% against -0.73%).
- Against the market: long side -2.07% a year (Sharpe -0.53), short side 1.36% (Sharpe 0.37; positive = its names lagged the market); long share 292%. Raw: long 5.70%, short -6.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -62% | 0.46% | 0.16 | 0.33 |
| mid | 25% | -0.18% | -0.06 | 0.34 |
| high | 137% | -1.00% | -0.41 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.216% | 29.6% | 210 |
| BBIO@2019-06-27 | BBIO | -0.171% | 23.4% | 35 |
| EPZM@2013-05-31 | EPZM | 0.170% | -23.3% | 230 |
| ESPR@2013-06-26 | ESPR | -0.160% | 21.9% | 252 |
| AVII@2004-01-02 | SRPT | 0.127% | -17.4% | 298 |
| HRTX@2014-01-23 | HRTX | -0.126% | 17.3% | 211 |
| GLNG@2004-01-02 | GLNG | 0.124% | -17.0% | 323 |
| WATT@2014-03-28 | WATT | 0.120% | -16.4% | 91 |
| PRVB@2018-07-24 | PRVB | -0.113% | 15.5% | 38 |
| ALNY@2004-05-28 | ALNY | -0.113% | 15.4% | 286 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.02175 | 73.9% | 1.6062% | -22.0% |  |
| 2014-01-02 | KNDI@2008-03-18 | KNDI | 0.08664 | 15.7% | 1.3594% | -18.7% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | 0.03455 | -38.4% | -1.3265% | 18.2% |  |
| 2021-05-28 | PRVB@2018-07-24 | PRVB | 0.04517 | -28.7% | -1.2985% | 17.8% |  |
| 2019-01-04 | EPZM@2013-05-31 | EPZM | 0.03340 | 32.8% | 1.0947% | -15.0% |  |
| 2021-12-31 | BBIO@2019-06-27 | BBIO | -0.07223 | 14.6% | -1.0574% | 14.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.01019 | 99.8% | -1.0164% | 14.0% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.01324 | 74.1% | -0.9814% | 13.5% |  |
| 2021-01-04 | ARCT@2017-11-16 | ARCT | -0.07654 | 12.7% | -0.9740% | 13.4% |  |
| 2020-06-11 | CRON@2018-02-27 | CRON | -0.05895 | -15.4% | 0.9086% | -12.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.05 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **37,172**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
