# r2_nw7_large_move_no_news_reversal__e_hardf

Contrast leg (variant e): +z[k] (follow the move) where |z[k]| >= 2.5 and k had a focused hard corporate article (one-ticker non-LIST CORP), not earnings; decayed over k+1 .. k+10.

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.15** |
| Sharpe, gross, unsmoothed | -0.28 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.18 / -0.15 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.30 / -0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 26% / 31% / 106% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.41 |
| IC t-stat (Newey-West, 10 lags) | -0.96 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0049 / -1.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.90 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.49 |
| annual return, net of 5 bps | -0.08% |
| daily turnover | 4.6% |
| cost-model cost a year | 2.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.45% / 0.32% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 50% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.12 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.28 | -0.42 |
| residual Sharpe after momentum and reversal | 0.18 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.30 | 0.27 |
| rank IC x 100 | -0.06 | -0.03 |
| IC t-stat | -0.96 | -0.41 |
| P&L t-stat, gross, unsmoothed | -0.90 | -1.26 |
| Sharpe, gross, best-net half-life | 0.15 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | -0.02 |
| best-net half-life | 40 | 40 |
| style R² | 0.04 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.15 | **0.18** | 0.13 | -0.13 | 0.02 |
| unsmoothed (h0) | -0.28 | -0.15 | 0.02 | -0.44 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.09 | -0.04 | 0.07 | 0.01 | -0.11 | 0.10 | 0.07 | -0.00 | 0.06 | -0.01 | -0.07 | -0.02 | -0.03 | 0.01 | 0.04 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.75 | -0.28 | -6.86% | 4.15% | 32.9% |
| 2 | -0.47 | -0.16 | -3.81% | 2.40% | 19.0% |
| 5 | -0.55 | -0.31 | -4.22% | 1.68% | 13.3% |
| 10 | -0.37 | -0.17 | -2.38% | 1.09% | 8.7% |
| 20 | -0.49 | -0.31 | -2.75% | 0.77% | 6.1% |
| 40 | -0.02 | 0.15 | -0.08% | 0.58% | 4.6% |
| 60 | -0.22 | -0.03 | -0.86% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | 0.03 | 0.05 | -0.11 | -0.06 | -0.02 | -0.02 | 0.06 | 0.05 | 0.07 | 0.05 | 0.04 | -0.01 | -0.05 | 0.01 | 0.02 | -0.04 | -0.03 | -0.07 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | -1.04 | -1.31 | -2.31 | -2.90 | -1.04 | -1.31 |
| 2013 | 0.10 | 1.38 | 1.09 | 2.10 | 1.12 | 1.38 | 1.09 |
| 2014 | -0.21 | -0.92 | -1.07 | -1.54 | -2.24 | -0.92 | -1.07 |
| 2015 | -0.30 | 0.38 | 0.17 | -1.26 | -1.79 | 0.38 | 0.17 |
| 2016 | -0.30 | -0.87 | -1.11 | -0.65 | -1.07 | -0.87 | -1.11 |
| 2017 | 0.20 | 1.44 | 1.24 | 0.63 | 0.23 | 1.44 | 1.24 |
| 2018 | -0.20 | 0.95 | 0.74 | -0.41 | -1.00 | 0.95 | 0.74 |
| 2019 | -0.49 | 0.69 | 0.59 | -0.31 | -0.54 | 0.69 | 0.59 |
| 2020 | 0.33 | -1.35 | -1.52 | 0.43 | 0.18 | -1.35 | -1.52 |
| 2021 | 0.37 | 0.81 | 0.69 | 0.49 | 0.24 | 0.81 | 0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.15

- Top 1% of name-days: 26% of the gross P&L (31% of the absolute contributions); top 10 names: 106%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 1.39% against 0.75%).
- Against the market: long side 0.45% a year (Sharpe 0.10), short side 0.32% (Sharpe 0.07; positive = its names lagged the market); long share 59%. Raw: long 7.84%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 190% | 1.42% | 0.53 | 0.27 |
| mid | -78% | -0.58% | -0.17 | 0.36 |
| high | -12% | -0.09% | -0.04 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRTA@2012-12-21 | PRTA | 0.627% | 83.7% | 703 |
| PBYI@2012-10-19 | PBYI | -0.626% | -83.5% | 1254 |
| IMMU@2004-01-02 |  | 0.409% | 54.5% | 806 |
| CY@2004-01-02 |  | 0.354% | 47.2% | 1902 |
| FANG@2012-10-12 | FANG | 0.311% | 41.5% | 947 |
| ITCI@2014-01-31 | ITCI | -0.293% | -39.0% | 1151 |
| MRNA@2018-12-07 | MRNA | 0.280% | 37.3% | 465 |
| PLUG@2004-01-02 | PLUG | -0.270% | -36.0% | 387 |
| DVAX@2004-02-19 | DVAX | 0.239% | 31.9% | 865 |
| SRNE@2013-10-25 | SRNE | -0.234% | -31.2% | 287 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.01509 | 295.4% | -4.4575% | -59.5% |  |
| 2019-06-03 | CY@2004-01-02 | CY | 0.12318 | 23.8% | 2.9377% | 39.2% |  |
| 2019-12-16 | WVE@2015-11-11 | WVE | 0.04479 | -55.3% | -2.4790% | -33.1% |  |
| 2019-11-13 | CDLX@2018-02-09 | CDLX | -0.03318 | 42.9% | -1.4229% | -19.0% |  |
| 2021-02-12 | PRTA@2012-12-21 | PRTA | 0.02892 | 45.5% | 1.3173% | 17.6% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | 0.02635 | -49.5% | -1.3035% | -17.4% |  |
| 2019-11-11 | CARB@2011-08-11 | CARB | 0.04972 | 24.7% | 1.2294% | 16.4% |  |
| 2019-09-23 | CPRX@2006-11-08 | CPRX | -0.07241 | -16.8% | 1.2141% | 16.2% |  |
| 2019-08-09 | TRUE@2014-05-16 | TRUE | -0.04449 | -27.0% | 1.1999% | 16.0% |  |
| 2020-12-14 | FIXX@2018-03-28 | FIXX | -0.06769 | 17.0% | -1.1513% | -15.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.28

- Top 1% of name-days: 84% of the gross P&L (15% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe -0.29 (return a year -2.40% against -2.58%).
- Against the market: long side -2.26% a year (Sharpe -0.31), short side -0.33% (Sharpe -0.05; positive = its names lagged the market); long share 87%. Raw: long 0.88%, short -3.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -23% | 0.58% | 0.12 | 0.13 |
| mid | 81% | -2.10% | -0.34 | 0.18 |
| high | 41% | -1.07% | -0.21 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.810% | -31.4% | 152 |
| VVUS@2004-01-02 | VVUS | -0.624% | 24.2% | 29 |
| PRTA@2012-12-21 | PRTA | 0.612% | -23.7% | 35 |
| RDUS@2014-06-06 | RDUS | 0.582% | -22.6% | 42 |
| EGRX@2014-02-12 | EGRX | -0.504% | 19.5% | 60 |
| ZFGN@2014-06-19 | ZFGN | -0.493% | 19.1% | 26 |
| RVNC@2014-02-06 | RVNC | -0.473% | 18.3% | 58 |
| HRTX@2014-01-23 | HRTX | -0.427% | 16.5% | 88 |
| ARIA@2004-01-02 | ARIA | 0.413% | -16.0% | 114 |
| NLNK@2011-11-11 | NLNK | 0.397% | -15.4% | 17 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.11439 | 73.9% | 8.4482% | -32.8% |  |
| 2017-06-30 | CARA@2014-01-31 | CARA | 0.15142 | -39.7% | -6.0069% | 23.3% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.07523 | 77.5% | -5.8331% | 22.6% |  |
| 2021-02-12 | PRTA@2012-12-21 | PRTA | 0.11716 | 45.5% | 5.3358% | -20.7% |  |
| 2017-06-08 | NLNK@2011-11-11 | NLNK | -0.11237 | -41.2% | 4.6345% | -18.0% |  |
| 2014-08-12 | TKMR@2010-11-15 | TKMR | 0.16576 | -21.8% | -3.6147% | 14.0% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.06584 | -50.7% | -3.3391% | 12.9% |  |
| 2021-12-09 | RETA@2016-05-26 | RETA | -0.06685 | -46.5% | 3.1092% | -12.1% |  |
| 2021-02-08 | NABI@2004-01-02 | VXRT | -0.13099 | 23.5% | -3.0791% | 11.9% |  |
| 2013-10-11 | ARIA@2004-01-02 | ARIA | -0.14307 | -21.3% | 3.0411% | -11.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.03 | -0.18 |

## Trials

Trials in this window, every evaluation counted: **52,488**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
