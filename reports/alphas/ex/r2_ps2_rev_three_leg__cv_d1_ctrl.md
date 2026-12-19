# r2_ps2_rev_three_leg__cv_d1_ctrl

Control: the old rev_close_vwap traded one session later, -ln(close/vwap) of t-1.

Family PS, catalogue idea PS2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.23** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.01 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.28 / 0.80 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 78% / 14% / -4% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.05 |
| IC t-stat (Newey-West, 10 lags) | -0.14 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.89 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.35 |
| Sharpe, net, traded one session later | -0.62 |
| Sharpe, net of the cost model ($100M) | -2.18 |
| annual return, net of 5 bps | -1.19% |
| daily turnover | 18.2% |
| cost-model cost a year | 7.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / 0.61% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.23 | 0.98 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.77 | 0.38 |
| residual Sharpe after momentum and reversal | 1.01 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 1.28 | 1.01 |
| rank IC x 100 | -0.02 | -0.02 |
| IC t-stat | -0.14 | -0.15 |
| P&L t-stat, gross, unsmoothed | 1.89 | 1.09 |
| Sharpe, gross, best-net half-life | 0.45 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 | -0.30 |
| best-net half-life | 40 | 40 |
| style R² | 0.55 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.23 | **1.01** | -0.05 | 0.53 | 0.52 |
| unsmoothed (h0) | 0.77 | 0.46 | -0.00 | 0.30 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.25 | 0.03 | -0.11 | 0.03 | 0.26 | -0.52 | -0.37 | -0.28 | -0.24 | 0.26 | 0.33 | 0.23 | 0.24 | -0.15 | 0.55 | -0.99 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.33 | 0.77 | -15.13% | 16.72% | 132.7% |
| 2 | -2.35 | 1.23 | -6.50% | 9.67% | 76.7% |
| 5 | -1.18 | 1.23 | -3.25% | 6.38% | 50.7% |
| 10 | -0.67 | 1.06 | -1.84% | 4.52% | 35.9% |
| 20 | -0.47 | 0.74 | -1.33% | 3.19% | 25.3% |
| 40 | -0.39 | 0.45 | -1.19% | 2.29% | 18.2% |
| 60 | -0.40 | 0.29 | -1.26% | 1.93% | 15.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | 0.01 | 0.10 | -0.15 | -0.09 | 0.20 | -0.15 | 0.05 | -0.14 | -0.14 | 0.14 | 0.08 | 0.04 | -0.04 | 0.04 | -0.00 | -0.07 | 0.04 | -0.11 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 1.71 | -3.79 | 1.84 | -8.90 | 1.07 | 0.24 |
| 2013 | 0.06 | 2.76 | -4.53 | 1.89 | -11.66 | 0.96 | -0.42 |
| 2014 | -0.26 | 0.23 | -4.74 | -0.47 | -10.33 | -0.07 | -1.28 |
| 2015 | 0.37 | 2.62 | -2.14 | 1.35 | -7.40 | -0.77 | -1.58 |
| 2016 | -0.09 | 0.68 | -3.92 | 1.19 | -7.29 | 1.22 | -0.08 |
| 2017 | 0.27 | 0.82 | -5.23 | 0.76 | -10.46 | 0.69 | -0.34 |
| 2018 | 0.25 | 0.56 | -5.17 | 1.48 | -9.28 | -0.85 | -1.85 |
| 2019 | -0.93 | -0.69 | -6.16 | -2.35 | -12.64 | 0.44 | -0.48 |
| 2020 | 0.35 | 2.55 | 0.93 | 1.90 | -1.56 | 0.78 | 0.27 |
| 2021 | -0.44 | 0.98 | -2.13 | 0.02 | -5.38 | 1.03 | 0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.23

- Top 1% of name-days: 78% of the gross P&L (14% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 1.28 (return a year 3.40% against 3.42%).
- Against the market: long side 1.84% a year (Sharpe 1.04), short side 1.58% (Sharpe 1.09; positive = its names lagged the market); long share 54%. Raw: long 9.72%, short -6.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.84% | 0.66 | 0.36 |
| mid | 44% | 1.51% | 1.17 | 0.34 |
| high | 31% | 1.07% | 0.89 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.093% | -2.7% | 2328 |
| CZR@2012-02-08 |  | -0.043% | -1.3% | 1823 |
| CHRS@2014-11-06 | CHRS | 0.041% | 1.2% | 1491 |
| ALNY@2004-05-28 | ALNY | -0.039% | -1.1% | 2517 |
| ZAGG@2009-11-10 | ZAGG | 0.038% | 1.1% | 1087 |
| IPOA@2017-09-29 | SPCE | -0.037% | -1.1% | 545 |
| MXWL@2004-01-02 | MXWL | -0.035% | -1.0% | 901 |
| ONCE@2015-01-30 |  | -0.035% | -1.0% | 982 |
| LCI@2004-01-02 | LCI | 0.033% | 1.0% | 1639 |
| DERM@2014-10-03 |  | 0.033% | 1.0% | 753 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00269 | 199.7% | -0.5382% | -1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00212 | 171.6% | 0.3643% | 1.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00203 | 120.1% | -0.2440% | -0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00119 | 170.8% | 0.2027% | 0.6% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00189 | 88.3% | 0.1673% | 0.5% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00197 | 84.4% | 0.1662% | 0.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00199 | 81.1% | -0.1613% | -0.5% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.00257 | -61.9% | 0.1592% | 0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00134 | 109.7% | 0.1466% | 0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00119 | 121.7% | -0.1446% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.77

- Top 1% of name-days: 91% of the gross P&L (13% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 1.82% against 1.84%).
- Against the market: long side 0.87% a year (Sharpe 0.54), short side 0.98% (Sharpe 0.71; positive = its names lagged the market); long share 47%. Raw: long 8.75%, short -6.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.28% | 0.26 | 0.36 |
| mid | 52% | 0.96% | 0.78 | 0.34 |
| high | 32% | 0.60% | 0.55 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.060% | -3.3% | 2285 |
| CHRS@2014-11-06 | CHRS | 0.047% | 2.5% | 1491 |
| RAD@2004-01-02 | RAD | -0.045% | -2.5% | 1488 |
| CVM@2004-01-02 | CVM | 0.036% | 1.9% | 588 |
| ALNY@2004-05-28 | ALNY | -0.034% | -1.9% | 2517 |
| CENX@2004-01-02 | CENX | 0.033% | 1.8% | 1972 |
| MBI@2004-01-02 | MBI | -0.031% | -1.7% | 2517 |
| VRX@2004-01-02 | BHC | 0.031% | 1.7% | 2517 |
| AVII@2004-01-02 | SRPT | -0.031% | -1.7% | 2327 |
| MXWL@2004-01-02 | MXWL | -0.030% | -1.6% | 901 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00097 | 281.1% | -0.2724% | -1.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00251 | 103.9% | -0.2609% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00120 | 193.5% | 0.2317% | 1.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00099 | 199.7% | -0.1982% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00115 | 171.6% | 0.1974% | 1.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00053 | 295.4% | -0.1570% | -0.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00091 | 172.2% | -0.1570% | -0.9% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00173 | 88.3% | 0.1524% | 0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00112 | 130.4% | -0.1460% | -0.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00131 | 110.5% | 0.1449% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | 0.06 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **77,436**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
