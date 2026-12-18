# r2_ps45_rule201_trigger_daily__1530_exp_a12

After expiry held over the first two unrestricted days: -1 on names triggered on day t-1 or t-2 and not again since (longer-hold variant; the age profile has -27 / -6 bp at ages 1 / 2 against near misses).

Family PS, catalogue idea PS45; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.71** |
| Sharpe, gross, unsmoothed | 1.71 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.79 / 1.79 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.00 / 2.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 50% / 3% |
| rank IC (1 session ahead), mean | -0.0057 |
| IC information ratio, annualised | -0.70 |
| IC t-stat (Newey-West, 10 lags) | -2.26 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0134 / -1.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.89 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | -1.50 |
| Sharpe, net of the cost model ($100M) | -12.68 |
| annual return, net of 5 bps | 1.74% |
| daily turnover | 84.6% |
| cost-model cost a year | 116.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.30% / 12.36% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.71 | 1.50 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.71 | 1.50 |
| residual Sharpe after momentum and reversal | 1.79 | 1.63 |
| Sharpe, gross, returns clipped at ±30% | 2.00 | 1.75 |
| rank IC x 100 | -0.57 | -0.08 |
| IC t-stat | -2.26 | -0.49 |
| P&L t-stat, gross, unsmoothed | 4.89 | 4.31 |
| Sharpe, gross, best-net half-life | 1.71 | 1.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.42 |
| best-net half-life | 0 | 0 |
| style R² | 0.05 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.71 | **1.79** | 0.03 | -0.21 | 0.01 |
| unsmoothed (h0) | 1.71 | 1.79 | 0.03 | -0.21 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.08 | -0.08 | -0.02 | 0.05 | -0.11 | 0.02 | 0.11 | 0.02 | -0.04 | -0.04 | -0.05 | 0.04 | -0.05 | 0.00 | 0.05 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.24 | 1.71 | 1.74% | 10.66% | 84.6% |
| 2 | -0.00 | 0.92 | -0.01% | 4.32% | 34.3% |
| 5 | -0.15 | 0.48 | -0.63% | 2.41% | 19.1% |
| 10 | -0.28 | 0.19 | -1.09% | 1.59% | 12.6% |
| 20 | -0.36 | 0.00 | -1.37% | 1.13% | 9.0% |
| 40 | -0.34 | -0.04 | -1.32% | 0.90% | 7.2% |
| 60 | -0.28 | -0.01 | -1.13% | 0.84% | 6.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.57 | -0.69 | -0.64 | -0.65 | -0.84 | -0.64 | -0.56 | -0.74 | -0.79 | -0.76 | -0.98 | -0.74 | -0.74 | -0.81 | -0.86 | -0.70 | -0.62 | -0.68 | -0.73 | -0.72 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.11 | 1.01 | -0.45 | 1.01 | -0.45 | 1.01 | -0.45 |
| 2013 | -0.56 | 2.77 | 1.09 | 2.77 | 1.09 | 2.77 | 1.09 |
| 2014 | -0.96 | 3.22 | 1.43 | 3.22 | 1.43 | 3.22 | 1.43 |
| 2015 | -1.42 | 3.14 | 1.73 | 3.14 | 1.73 | 3.14 | 1.73 |
| 2016 | 0.97 | 0.30 | -1.13 | 0.30 | -1.13 | 0.30 | -1.13 |
| 2017 | -0.45 | 2.42 | 0.78 | 2.42 | 0.78 | 2.42 | 0.78 |
| 2018 | -0.36 | 1.94 | 0.37 | 1.94 | 0.37 | 1.94 | 0.37 |
| 2019 | 0.38 | 1.26 | -0.08 | 1.26 | -0.08 | 1.26 | -0.08 |
| 2020 | -0.06 | 1.07 | -0.41 | 1.07 | -0.41 | 1.07 | -0.41 |
| 2021 | -2.17 | 0.89 | -0.30 | 0.89 | -0.30 | 0.89 | -0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.71

- Top 1% of name-days: 59% of the gross P&L (50% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 2.00 (return a year 13.13% against 12.65%).
- Against the market: long side 0.30% a year (Sharpe 0.09), short side 12.36% (Sharpe 1.48; positive = its names lagged the market); long share 2%. Raw: long 8.18%, short 4.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 6.55% | 1.50 | 0.34 |
| mid | 26% | 3.28% | 0.70 | 0.34 |
| high | 22% | 2.82% | 0.72 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.785% | -6.2% | 2262 |
| APPY@2007-08-28 | RIOT | 0.463% | 3.7% | 434 |
| MGNX@2013-10-10 | MGNX | -0.423% | -3.3% | 1712 |
| OSG@2004-01-02 | OSG | 0.409% | 3.2% | 207 |
| BBIO@2019-06-27 | BBIO | 0.369% | 2.9% | 290 |
| FRED@2004-01-02 | FRED | 0.367% | 2.9% | 1392 |
| OSTK@2004-01-02 | OSTK | 0.348% | 2.8% | 2117 |
| ZFGN@2014-06-19 | ZFGN | 0.337% | 2.7% | 246 |
| TSRO@2012-06-28 |  | -0.336% | -2.7% | 1350 |
| INHX@2004-06-04 |  | -0.335% | -2.7% | 28 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.03921 | 130.4% | -5.1143% | -4.0% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.06130 | 73.9% | -4.5274% | -3.6% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.05531 | -72.0% | 3.9814% | 3.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.02484 | 145.0% | -3.6001% | -2.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.02340 | 140.1% | -3.2793% | -2.6% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | -0.04202 | -60.6% | 2.5456% | 2.0% |  |
| 2018-12-03 | TSRO@2012-06-28 | TSRO | -0.03786 | 58.5% | -2.2136% | -1.8% |  |
| 2016-05-25 | AVII@2004-01-02 | SRPT | -0.07222 | 26.6% | -1.9230% | -1.5% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | -0.03430 | -54.2% | 1.8581% | 1.5% |  |
| 2021-06-30 | CVM@2004-01-02 | CVM | -0.05656 | -32.3% | 1.8296% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.62 | -0.52 | -0.46 |

## Trials

Trials in this window, every evaluation counted: **47,154**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
