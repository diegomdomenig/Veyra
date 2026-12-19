# r2_fq89_believable_earnings_composite__xst_small

__xst outside the 1,000 largest names only.

Family FU-Q, catalogue idea FQ89; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.70 / 0.70 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.02 / 1.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -47% / 11% / 11% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 2.11 |
| IC t-stat (Newey-West, 10 lags) | 6.24 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0066 / 6.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.29 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | 0.83% |
| daily turnover | 5.1% |
| cost-model cost a year | 2.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.43% / 0.24% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.25 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.77 | 0.25 |
| residual Sharpe after momentum and reversal | 0.70 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 1.02 | 0.47 |
| rank IC x 100 | 0.40 | 0.53 |
| IC t-stat | 6.24 | 6.45 |
| P&L t-stat, gross, unsmoothed | 2.29 | 0.73 |
| Sharpe, gross, best-net half-life | 0.77 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | -0.01 |
| best-net half-life | 0 | 0 |
| style R² | 0.24 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.77 | **0.70** | 0.10 | 0.01 | 0.04 |
| unsmoothed (h0) | 0.77 | 0.70 | 0.10 | 0.01 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.16 | -0.25 | -0.01 | 0.11 | -0.16 | 0.14 | 0.00 | 0.12 | 0.17 | -0.02 | -0.16 | 0.26 | -0.07 | 0.04 | 0.24 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.37 | 0.77 | 0.83% | 0.64% | 5.1% |
| 2 | 0.35 | 0.66 | 0.79% | 0.44% | 3.5% |
| 5 | 0.31 | 0.60 | 0.70% | 0.39% | 3.1% |
| 10 | 0.26 | 0.54 | 0.58% | 0.36% | 2.8% |
| 20 | 0.22 | 0.49 | 0.48% | 0.33% | 2.7% |
| 40 | 0.21 | 0.48 | 0.44% | 0.32% | 2.5% |
| 60 | 0.21 | 0.48 | 0.45% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.41 | 0.41 | 0.41 | 0.40 | 0.40 | 0.39 | 0.40 | 0.40 | 0.39 | 0.39 | 0.39 | 0.37 | 0.37 | 0.38 | 0.39 | 0.38 | 0.39 | 0.38 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 0.13 | -0.33 | 0.13 | -0.33 | 0.13 | -0.33 |
| 2013 | 0.27 | 0.05 | -0.42 | 0.05 | -0.42 | 0.05 | -0.42 |
| 2014 | 0.56 | 1.00 | 0.58 | 1.00 | 0.58 | 1.00 | 0.58 |
| 2015 | 0.76 | 2.94 | 2.52 | 2.94 | 2.52 | 2.94 | 2.52 |
| 2016 | 0.19 | 0.50 | 0.07 | 0.50 | 0.07 | 0.50 | 0.07 |
| 2017 | 0.15 | -0.26 | -0.70 | -0.26 | -0.70 | -0.26 | -0.70 |
| 2018 | 0.81 | 2.54 | 2.14 | 2.54 | 2.14 | 2.54 | 2.14 |
| 2019 | 0.10 | -0.65 | -1.05 | -0.65 | -1.05 | -0.65 | -1.05 |
| 2020 | -0.00 | -0.81 | -1.15 | -0.81 | -1.15 | -0.81 | -1.15 |
| 2021 | 0.91 | 2.54 | 2.19 | 2.54 | 2.19 | 2.54 | 2.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.77

- Top 1% of name-days: -47% of the gross P&L (11% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 2.21% against 1.73%).
- Against the market: long side 1.43% a year (Sharpe 0.53), short side 0.24% (Sharpe 0.08; positive = its names lagged the market); long share 86%. Raw: long 9.30%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 95% | 1.64% | 0.97 | 0.63 |
| mid | 13% | 0.23% | 0.16 | 0.33 |
| high | -8% | -0.14% | -0.22 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MED@2004-01-02 | MED | 0.092% | 5.3% | 2465 |
| AMBA@2012-10-10 | AMBA | 0.090% | 5.2% | 1919 |
| BCEI@2011-12-15 |  | 0.086% | 5.0% | 1590 |
| ITCI@2014-01-31 | ITCI | -0.080% | -4.6% | 1592 |
| MDC@2004-01-02 | MDC | -0.079% | -4.6% | 2424 |
| AXSM@2015-11-19 | AXSM | 0.071% | 4.1% | 563 |
| USNA@2004-01-02 | USNA | 0.067% | 3.9% | 2431 |
| PATK@2004-01-02 | PATK | 0.066% | 3.8% | 1491 |
| UNFI@2004-01-02 | UNFI | -0.065% | -3.7% | 1547 |
| SPWRA@2008-09-30 | SPWR | -0.064% | -3.7% | 1376 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00345 | 171.6% | -0.5913% | -3.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00263 | 145.0% | -0.3811% | -2.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00186 | 193.5% | -0.3607% | -2.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00286 | 121.7% | -0.3480% | -2.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00195 | 172.2% | -0.3366% | -1.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00298 | 110.5% | -0.3298% | -1.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00282 | 112.4% | -0.3165% | -1.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00205 | 146.0% | 0.2996% | 1.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00103 | 281.1% | 0.2899% | 1.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00161 | 170.8% | -0.2752% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.61 | 0.36 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **90,267**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
