# r2_nw19_news_day_momentum__topcov10

Main (catalogue sign) among the 10% of names with the highest share of news days in their size half, gated.

Family NW, catalogue idea NW19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.20** |
| Sharpe, gross, unsmoothed | -0.25 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.31 / -0.30 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.27 / -0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -46% / 27% / -243% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.07 |
| IC t-stat (Newey-West, 10 lags) | -0.22 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0023 / -1.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.75 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.49 |
| annual return, net of 5 bps | -1.84% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / -1.32% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.20 | 0.01 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.25 | -0.16 |
| residual Sharpe after momentum and reversal | -0.31 | -0.13 |
| Sharpe, gross, returns clipped at ±30% | -0.27 | -0.08 |
| rank IC x 100 | -0.01 | -0.10 |
| IC t-stat | -0.22 | -1.91 |
| P&L t-stat, gross, unsmoothed | -0.75 | -0.45 |
| Sharpe, gross, best-net half-life | -0.20 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.20 | **-0.31** | 0.13 | 0.14 | 0.02 |
| unsmoothed (h0) | -0.25 | -0.30 | 0.15 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | 0.14 | 0.01 | -0.02 | 0.17 | 0.10 | -0.10 | 0.10 | -0.06 | -0.05 | -0.07 | -0.09 | -0.07 | 0.12 | 0.06 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.56 | -0.25 | -3.81% | 1.89% | 15.0% |
| 2 | -0.42 | -0.24 | -2.81% | 0.93% | 7.4% |
| 5 | -0.40 | -0.26 | -2.64% | 0.69% | 5.5% |
| 10 | -0.38 | -0.25 | -2.42% | 0.58% | 4.6% |
| 20 | -0.37 | -0.24 | -2.26% | 0.50% | 4.0% |
| 40 | -0.33 | -0.21 | -1.96% | 0.46% | 3.6% |
| 60 | -0.32 | -0.20 | -1.84% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.04 | -0.02 | -0.02 | -0.02 | -0.06 | -0.03 | -0.03 | -0.06 | -0.07 | -0.05 | -0.04 | -0.03 | -0.03 | -0.05 | -0.08 | -0.08 | -0.08 | -0.07 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | -2.17 | -2.32 | -0.97 | -1.41 | -2.17 | -2.32 |
| 2013 | -0.16 | -1.73 | -1.86 | -1.81 | -2.13 | -1.73 | -1.86 |
| 2014 | -0.01 | 0.16 | 0.01 | -0.36 | -0.81 | 0.16 | 0.01 |
| 2015 | -0.02 | -1.41 | -1.53 | -0.98 | -1.28 | -1.41 | -1.53 |
| 2016 | -0.04 | -0.09 | -0.20 | -0.30 | -0.55 | -0.09 | -0.20 |
| 2017 | 0.08 | -1.09 | -1.23 | -1.21 | -1.60 | -1.09 | -1.23 |
| 2018 | -0.16 | 0.52 | 0.38 | -0.51 | -0.84 | 0.52 | 0.38 |
| 2019 | -0.15 | -1.09 | -1.21 | -1.18 | -1.51 | -1.09 | -1.21 |
| 2020 | 0.27 | 2.52 | 2.41 | 2.57 | 2.30 | 2.52 | 2.41 |
| 2021 | 0.17 | 0.45 | 0.35 | 0.58 | 0.32 | 0.45 | 0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.20

- Top 1% of name-days: -46% of the gross P&L (27% of the absolute contributions); top 10 names: -243%.
- Returns clipped at ±30%: gross Sharpe -0.27 (return a year -1.43% against -1.15%).
- Against the market: long side 0.24% a year (Sharpe 0.04), short side -1.32% (Sharpe -0.25; positive = its names lagged the market); long share -23%. Raw: long 8.02%, short -9.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 145% | -1.67% | -0.70 | 0.09 |
| mid | 140% | -1.62% | -0.48 | 0.21 |
| high | -185% | 2.14% | 0.46 | 0.71 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.733% | -63.6% | 947 |
| AMD@2004-01-02 | AMD | 0.711% | -61.7% | 1273 |
| MNK@2013-07-01 | MNK | 0.594% | -51.6% | 1234 |
| TSLA@2010-06-29 | TSLA | 0.570% | -49.5% | 2337 |
| BLNK@2018-02-14 | BLNK | 0.536% | -46.5% | 336 |
| WFR@2004-01-02 | SUNE | -0.505% | 43.8% | 269 |
| VRX@2004-01-02 | BHC | 0.480% | -41.7% | 2125 |
| AVII@2004-01-02 | SRPT | 0.436% | -37.8% | 2228 |
| TKMR@2010-11-15 | ABUS | -0.390% | 33.8% | 328 |
| IMMU@2004-01-02 |  | -0.370% | 32.1% | 921 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.03986 | -81.4% | 3.2438% | -28.2% | yes |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.02532 | 120.1% | -3.0408% | 26.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.03327 | -84.5% | 2.8124% | -24.4% | yes |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | -0.03770 | -54.2% | 2.0420% | -17.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.01799 | 112.4% | -2.0217% | 17.6% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.03240 | -51.5% | 1.6673% | -14.5% |  |
| 2016-01-15 | AVII@2004-01-02 | SRPT | 0.02742 | -54.9% | -1.5041% | 13.1% |  |
| 2020-11-09 | ARCT@2017-11-16 | ARCT | -0.03252 | -45.4% | 1.4757% | -12.8% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.02050 | 68.1% | -1.3950% | 12.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.01432 | 95.2% | 1.3639% | -11.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.25

- Top 1% of name-days: -30% of the gross P&L (16% of the absolute contributions); top 10 names: -264%.
- Returns clipped at ±30%: gross Sharpe -0.36 (return a year -2.25% against -1.67%).
- Against the market: long side 0.08% a year (Sharpe 0.01), short side -1.66% (Sharpe -0.27; positive = its names lagged the market); long share -5%. Raw: long 7.86%, short -9.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 125% | -2.08% | -0.72 | 0.07 |
| mid | 112% | -1.87% | -0.50 | 0.19 |
| high | -137% | 2.28% | 0.41 | 0.74 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.892% | -53.4% | 854 |
| TSLA@2010-06-29 | TSLA | 0.572% | -34.2% | 2297 |
| MNK@2013-07-01 | MNK | 0.553% | -33.1% | 561 |
| FSLR@2006-11-17 | FSLR | 0.544% | -32.6% | 698 |
| AMD@2004-01-02 | AMD | 0.537% | -32.1% | 1273 |
| AMC@2013-12-18 | AMC | 0.493% | -29.5% | 701 |
| BLNK@2018-02-14 | BLNK | 0.465% | -27.9% | 336 |
| VRX@2004-01-02 | BHC | 0.404% | -24.2% | 1170 |
| Z@2011-07-20 | Z | -0.401% | 24.0% | 165 |
| MU@2004-01-02 | MU | 0.356% | -21.3% | 1588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.05048 | -81.4% | 4.1086% | -24.6% | yes |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.03871 | -84.5% | 3.2719% | -19.6% | yes |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.02646 | 112.4% | -2.9738% | 17.8% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | -0.04415 | -54.2% | 2.3912% | -14.3% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.04407 | -51.5% | 2.2681% | -13.6% |  |
| 2016-01-15 | AVII@2004-01-02 | SRPT | 0.03917 | -54.9% | -2.1486% | 12.9% |  |
| 2013-04-09 | FSLR@2006-11-17 | FSLR | 0.04397 | 45.5% | 2.0016% | -12.0% |  |
| 2021-01-07 | ARCT@2017-11-16 | ARCT | -0.05345 | 35.6% | -1.9056% | 11.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.01988 | 95.2% | 1.8929% | -11.3% |  |
| 2021-11-04 | PTIE@2004-01-02 | SAVA | -0.03863 | 49.0% | -1.8914% | 11.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.03 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **71,633**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
