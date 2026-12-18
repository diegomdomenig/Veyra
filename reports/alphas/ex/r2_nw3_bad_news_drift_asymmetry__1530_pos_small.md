# r2_nw3_bad_news_drift_asymmetry__1530_pos_small

[1530] __1530_pos in the small half.

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.59 / -0.13 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.56 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -111% / 29% / 2% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.06 |
| IC t-stat (Newey-West, 10 lags) | -0.13 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0066 / -1.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.22 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -1.11 |
| annual return, net of 5 bps | 0.45% |
| daily turnover | 6.7% |
| cost-model cost a year | 4.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.02% / 1.50% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 45% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.67 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.07 | -0.09 |
| residual Sharpe after momentum and reversal | 0.59 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.66 |
| rank IC x 100 | -0.04 | 0.38 |
| IC t-stat | -0.13 | 1.69 |
| P&L t-stat, gross, unsmoothed | 0.22 | -0.28 |
| Sharpe, gross, best-net half-life | 0.64 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.33 |
| best-net half-life | 10 | 10 |
| style R² | 0.10 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.64 | **0.59** | -0.07 | 0.09 | 0.04 |
| unsmoothed (h0) | 0.07 | -0.13 | -0.02 | 0.18 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.18 | 0.05 | 0.01 | -0.07 | -0.00 | -0.11 | -0.14 | -0.08 | -0.13 | 0.05 | 0.12 | 0.11 | 0.10 | -0.01 | 0.10 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.82 | 0.07 | -2.19% | 2.26% | 17.9% |
| 2 | -0.58 | 0.06 | -1.54% | 1.55% | 12.3% |
| 5 | -0.19 | 0.33 | -0.49% | 1.14% | 9.0% |
| 10 | 0.19 | 0.64 | 0.45% | 0.84% | 6.7% |
| 20 | -0.03 | 0.32 | -0.08% | 0.58% | 4.6% |
| 40 | -0.21 | 0.09 | -0.48% | 0.43% | 3.4% |
| 60 | -0.11 | 0.18 | -0.24% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.30 | -0.26 | -0.07 | -0.57 | -0.44 | -0.63 | -0.55 | -0.64 | -0.81 | -0.78 | -1.00 | -1.21 | -0.99 | -1.11 | -0.92 | -0.97 | -0.82 | -0.55 | -0.90 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.41 | 1.18 | 0.62 | -0.03 | -1.33 | 1.18 | 0.62 |
| 2013 | 0.62 | 0.29 | -0.32 | -0.39 | -1.73 | 0.29 | -0.32 |
| 2014 | 0.15 | 0.38 | -0.14 | 1.62 | 0.36 | 0.38 | -0.14 |
| 2015 | -0.44 | 0.92 | 0.44 | 1.05 | -0.07 | 0.92 | 0.44 |
| 2016 | 0.66 | 0.76 | 0.36 | -0.67 | -1.61 | 0.76 | 0.36 |
| 2017 | 0.34 | 0.33 | -0.16 | 1.78 | 0.46 | 0.33 | -0.16 |
| 2018 | -0.36 | 0.15 | -0.26 | -0.82 | -1.63 | 0.15 | -0.26 |
| 2019 | 0.55 | 0.36 | -0.07 | -1.11 | -1.89 | 0.36 | -0.07 |
| 2020 | 0.19 | 0.65 | 0.34 | -0.48 | -0.97 | 0.65 | 0.34 |
| 2021 | -1.11 | 1.31 | 0.84 | 0.24 | -0.53 | 1.31 | 0.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.64

- Top 1% of name-days: -111% of the gross P&L (29% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.26% against 1.50%).
- Against the market: long side -0.02% a year (Sharpe -0.01), short side 1.50% (Sharpe 0.55; positive = its names lagged the market); long share -2%. Raw: long 6.21%, short -4.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.39% | 0.24 | 0.39 |
| mid | 40% | 0.61% | 0.34 | 0.32 |
| high | 34% | 0.51% | 0.45 | 0.15 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARWR@2004-09-03 | ARWR | 0.133% | 8.8% | 1202 |
| CCw@2015-06-19 | CC | -0.116% | -7.7% | 1135 |
| RRGB@2004-01-02 | RRGB | 0.095% | 6.3% | 2159 |
| TSRO@2012-06-28 |  | -0.095% | -6.3% | 1300 |
| ITCI@2014-01-31 | ITCI | 0.094% | 6.3% | 1346 |
| MNTA@2004-06-22 |  | -0.089% | -5.9% | 1886 |
| AKS@2004-01-02 | AKS | 0.089% | 5.9% | 782 |
| CARA@2014-01-31 | CARA | 0.085% | 5.7% | 1127 |
| SGMS@2004-01-02 | SGMS | -0.084% | -5.6% | 2159 |
| NVTA@2015-02-12 | NVTA | -0.081% | -5.4% | 615 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.01390 | 64.4% | -0.8948% | -6.0% |  |
| 2018-08-20 | LCI@2004-01-02 | LCI | -0.01191 | -60.4% | 0.7191% | 4.8% |  |
| 2018-12-03 | TSRO@2012-06-28 | TSRO | -0.01011 | 58.5% | -0.5912% | -3.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00398 | 121.7% | -0.4840% | -3.2% |  |
| 2020-08-06 | OSUR@2004-01-02 | OSUR | -0.01430 | -33.1% | 0.4739% | 3.2% |  |
| 2017-05-25 | AERI@2013-10-25 | AERI | -0.01345 | 34.0% | -0.4565% | -3.0% |  |
| 2019-10-07 | AKCA@2017-07-14 | AKCA | -0.01394 | 31.3% | -0.4367% | -2.9% |  |
| 2013-12-30 | PZZA@2004-01-02 | PZZA | -0.00861 | -48.9% | 0.4207% | 2.8% |  |
| 2014-01-14 | ICPT@2012-10-11 | ICPT | -0.01387 | -30.0% | 0.4159% | 2.8% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | -0.00671 | 61.9% | -0.4156% | -2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.07

- Top 1% of name-days: -1255% of the gross P&L (42% of the absolute contributions); top 10 names: -230%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.33% against 0.19%).
- Against the market: long side 0.73% a year (Sharpe 0.45), short side -0.55% (Sharpe -0.19; positive = its names lagged the market); long share 402%. Raw: long 3.74%, short -3.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -630% | -1.17% | -0.64 | 0.20 |
| mid | 560% | 1.04% | 0.58 | 0.17 |
| high | 170% | 0.31% | 0.27 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSRO@2012-06-28 |  | -0.149% | -80.1% | 741 |
| PTCT@2013-06-20 | PTCT | 0.143% | 77.0% | 820 |
| ITEK@2015-02-18 | RCKT | -0.125% | -67.6% | 208 |
| KRYS@2017-09-20 | KRYS | -0.116% | -62.8% | 232 |
| ERI@2014-09-22 | CZR | 0.115% | 62.2% | 453 |
| JCP@2004-01-02 | JCP | -0.112% | -60.2% | 688 |
| ZONA@2004-01-02 | RPRX | 0.101% | 54.4% | 349 |
| CCw@2015-06-19 | CC | -0.101% | -54.4% | 545 |
| ATRA@2014-10-16 | ATRA | -0.095% | -51.1% | 681 |
| FTSV@2018-06-28 |  | -0.089% | -48.0% | 31 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.01360 | 121.7% | -1.6549% | -89.4% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.01357 | 83.4% | -1.1316% | -61.1% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | -0.01497 | 61.9% | -0.9268% | -50.0% |  |
| 2018-12-03 | TSRO@2012-06-28 | TSRO | -0.01562 | 58.5% | -0.9136% | -49.3% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.01192 | 68.1% | -0.8112% | -43.8% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.01063 | 73.9% | -0.7851% | -42.4% |  |
| 2018-09-20 | CRBP@2015-04-16 | CRBP | -0.01359 | 53.6% | -0.7285% | -39.3% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00726 | -89.9% | 0.6520% | 35.2% | yes |
| 2020-03-12 | ERI@2014-09-22 | ERI | -0.01542 | -37.5% | 0.5783% | 31.2% |  |
| 2020-03-24 | CHEF@2011-07-28 | CHEF | -0.00966 | 55.2% | -0.5331% | -28.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.46 | 0.34 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **35,058**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
