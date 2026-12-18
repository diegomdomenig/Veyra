# r2_pa26_sparse_basket_coint__1530_eg

__1530 eligible only where the ADF t is below the Engle-Granger 5% value for 1 + k series (-3.34 .. -4.71).

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.27** |
| Sharpe, gross, unsmoothed | 1.27 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.18 / 1.18 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.24 / 1.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 13% / 35% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.43 |
| IC t-stat (Newey-West, 10 lags) | 1.25 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.50 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.62 |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -2.37 |
| annual return, net of 5 bps | -0.68% |
| daily turnover | 15.7% |
| cost-model cost a year | 7.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / 1.00% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 16% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.27 | 1.17 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.27 | 1.17 |
| residual Sharpe after momentum and reversal | 1.18 | 1.06 |
| Sharpe, gross, returns clipped at ±30% | 1.24 | 1.13 |
| rank IC x 100 | 0.16 | 0.09 |
| IC t-stat | 1.25 | 0.64 |
| P&L t-stat, gross, unsmoothed | 3.50 | 3.26 |
| Sharpe, gross, best-net half-life | 0.68 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.29 |
| best-net half-life | 5 | 5 |
| style R² | 0.17 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.27 | **1.18** | -0.10 | 0.19 | 0.10 |
| unsmoothed (h0) | 1.27 | 1.18 | -0.10 | 0.19 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.17 | 0.01 | -0.05 | 0.07 | 0.19 | -0.21 | -0.26 | -0.03 | -0.19 | 0.09 | 0.15 | 0.05 | 0.07 | -0.01 | 0.17 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | 1.27 | -1.69% | 4.92% | 39.0% |
| 2 | -0.49 | 0.71 | -1.18% | 2.62% | 20.8% |
| 5 | -0.30 | 0.68 | -0.68% | 1.98% | 15.7% |
| 10 | -0.41 | 0.47 | -0.86% | 1.58% | 12.5% |
| 20 | -0.56 | 0.12 | -1.12% | 1.11% | 8.8% |
| 40 | -0.64 | -0.10 | -1.22% | 0.78% | 6.2% |
| 60 | -0.55 | -0.07 | -1.02% | 0.64% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | -0.10 | -0.03 | -0.05 | -0.12 | -0.04 | -0.09 | -0.08 | -0.15 | -0.21 | -0.13 | -0.07 | -0.19 | -0.20 | -0.28 | -0.29 | -0.36 | -0.43 | -0.40 | -0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 2.71 | 0.28 | 2.71 | 0.28 | 2.21 | 1.16 |
| 2013 | -0.21 | 0.41 | -2.18 | 0.41 | -2.18 | -0.41 | -1.74 |
| 2014 | 0.31 | 1.01 | -1.24 | 1.01 | -1.24 | -0.22 | -1.36 |
| 2015 | -0.41 | -1.31 | -3.67 | -1.31 | -3.67 | -1.00 | -2.17 |
| 2016 | 0.54 | 1.21 | -0.83 | 1.21 | -0.83 | 1.57 | 0.61 |
| 2017 | 0.37 | 1.69 | -0.90 | 1.69 | -0.90 | -0.72 | -2.01 |
| 2018 | 0.23 | 1.48 | -0.85 | 1.48 | -0.85 | -0.70 | -1.81 |
| 2019 | -0.30 | -0.19 | -2.04 | -0.19 | -2.04 | 0.55 | -0.36 |
| 2020 | 0.46 | 2.66 | 1.54 | 2.66 | 1.54 | 1.80 | 1.14 |
| 2021 | 0.24 | 2.42 | 0.62 | 2.42 | 0.62 | 2.28 | 1.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.27

- Top 1% of name-days: 61% of the gross P&L (13% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe 1.24 (return a year 3.31% against 3.47%).
- Against the market: long side 1.70% a year (Sharpe 0.79), short side 1.78% (Sharpe 0.81; positive = its names lagged the market); long share 49%. Raw: long 9.58%, short -6.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.99% | 0.48 | 0.30 |
| mid | 39% | 1.35% | 0.61 | 0.33 |
| high | 33% | 1.14% | 0.72 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVLR@2018-06-15 | AVLR | 0.425% | 12.2% | 408 |
| RVNC@2014-02-06 | RVNC | 0.421% | 12.1% | 184 |
| AEIS@2004-01-02 | AEIS | 0.239% | 6.9% | 551 |
| ICPT@2012-10-11 | ICPT | 0.225% | 6.5% | 478 |
| ITEK@2015-02-18 | RCKT | -0.204% | -5.9% | 210 |
| BL@2016-10-28 | BL | 0.126% | 3.6% | 369 |
| MGNX@2013-10-10 | MGNX | 0.123% | 3.5% | 343 |
| TWLO@2016-06-23 | TWLO | -0.119% | -3.4% | 588 |
| MU@2004-01-02 | MU | -0.102% | -2.9% | 454 |
| CARA@2014-01-31 | CARA | 0.099% | 2.8% | 408 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | RVNC@2014-02-06 | RVNC | 0.22108 | 13.6% | 3.0038% | 8.7% |  |
| 2020-04-06 | AVLR@2018-06-15 | AVLR | 0.17288 | 11.6% | 2.0024% | 5.8% |  |
| 2020-04-01 | APPF@2015-06-26 | APPF | 0.14029 | -12.7% | -1.7867% | -5.1% |  |
| 2020-04-06 | AKCA@2017-07-14 | AKCA | -0.16300 | 8.2% | -1.3443% | -3.9% |  |
| 2020-04-02 | RVNC@2014-02-06 | RVNC | 0.15593 | 8.4% | 1.3118% | 3.8% |  |
| 2020-04-02 | ITEK@2015-02-18 | RCKT | -0.17972 | 6.5% | -1.1603% | -3.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00881 | 130.4% | 1.1491% | 3.3% |  |
| 2020-03-26 | BL@2016-10-28 | BL | 0.07179 | 15.9% | 1.1384% | 3.3% |  |
| 2020-03-24 | APPF@2015-06-26 | APPF | 0.07250 | 15.6% | 1.1280% | 3.3% |  |
| 2020-04-07 | AKCA@2017-07-14 | AKCA | -0.18407 | -5.6% | 1.0285% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | -0.07 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **60,216**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
