# r2_nw4_overnight_news_gap_drift__neg_1530_h10

As __neg_h10 scored z1530[t] at row t, then the full-day z[t] (the move to 15:30 instead of the gap).

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.45 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.33 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -132% / 32% / -16% |
| rank IC (1 session ahead), mean | -0.0038 |
| IC information ratio, annualised | -0.64 |
| IC t-stat (Newey-West, 10 lags) | -1.71 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0051 / 1.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.74 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.12 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.49 |
| annual return, net of 5 bps | 0.00% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.09% / 0.77% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 64% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.40 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.23 | 0.33 |
| residual Sharpe after momentum and reversal | 0.45 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.39 |
| rank IC x 100 | -0.38 | -0.10 |
| IC t-stat | -1.71 | -0.54 |
| P&L t-stat, gross, unsmoothed | 0.74 | 1.07 |
| Sharpe, gross, best-net half-life | 0.37 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | -0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.38 | **0.45** | 0.03 | -0.08 | 0.02 |
| unsmoothed (h0) | 0.23 | 0.38 | -0.01 | -0.14 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.07 | -0.02 | 0.05 | -0.07 | -0.13 | 0.17 | 0.05 | 0.02 | 0.03 | -0.04 | -0.02 | 0.05 | 0.02 | -0.00 | 0.07 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.86 | 0.23 | -2.57% | 3.10% | 24.6% |
| 2 | -0.58 | 0.16 | -1.68% | 1.97% | 15.6% |
| 5 | -0.35 | 0.27 | -0.94% | 1.47% | 11.7% |
| 10 | -0.12 | 0.38 | -0.28% | 0.96% | 7.6% |
| 20 | -0.09 | 0.33 | -0.20% | 0.64% | 5.1% |
| 40 | -0.02 | 0.36 | -0.04% | 0.47% | 3.7% |
| 60 | 0.00 | 0.37 | 0.00% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.38 | -0.44 | -0.52 | -0.49 | -0.49 | -0.53 | -0.22 | -0.27 | -0.36 | -0.24 | -0.17 | -0.16 | -0.26 | -0.32 | -0.46 | -0.36 | -0.43 | -0.24 | -0.34 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.66 | -0.34 | -1.01 | -0.30 | -1.73 | -0.93 | -1.42 |
| 2013 | -0.85 | 1.09 | 0.45 | 1.31 | 0.03 | 0.84 | 0.37 |
| 2014 | -0.29 | 0.51 | -0.17 | 0.10 | -1.28 | 0.44 | 0.03 |
| 2015 | 0.11 | 0.41 | -0.16 | -0.74 | -2.09 | -0.10 | -0.56 |
| 2016 | -0.55 | -2.27 | -2.79 | -2.05 | -3.12 | -0.40 | -0.83 |
| 2017 | -0.63 | 1.13 | 0.66 | 1.94 | 0.75 | 1.59 | 1.21 |
| 2018 | 0.36 | 1.65 | 1.18 | 2.09 | 0.90 | 1.79 | 1.44 |
| 2019 | -0.84 | 0.65 | 0.21 | -0.51 | -1.45 | -0.13 | -0.42 |
| 2020 | 0.78 | 0.69 | 0.34 | 0.41 | -0.25 | 0.03 | -0.28 |
| 2021 | -1.13 | 0.24 | -0.22 | 0.10 | -0.71 | 0.50 | 0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.38

- Top 1% of name-days: -132% of the gross P&L (32% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.76% against 0.92%).
- Against the market: long side -0.80% a year (Sharpe -0.48), short side 1.73% (Sharpe 0.64; positive = its names lagged the market); long share -86%. Raw: long 6.27%, short -5.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.01% | 0.01 | 0.26 |
| mid | 59% | 0.54% | 0.36 | 0.31 |
| high | 40% | 0.37% | 0.25 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WFR@2004-01-02 | SUNE | 0.112% | 12.1% | 666 |
| EGHT@2004-01-02 | EGHT | -0.102% | -11.1% | 2184 |
| SRNE@2013-10-25 | SRNE | -0.096% | -10.4% | 782 |
| PTCT@2013-06-20 | PTCT | -0.095% | -10.4% | 1704 |
| VNCE@2013-11-22 | VNCE | 0.090% | 9.8% | 182 |
| MWK@2019-06-12 | ATER | 0.090% | 9.8% | 154 |
| MCRB@2015-06-26 | MCRB | 0.075% | 8.2% | 685 |
| TKMR@2010-11-15 | ABUS | -0.073% | -7.9% | 442 |
| MNTA@2004-06-22 |  | -0.073% | -7.9% | 2120 |
| TCK@2006-06-29 | TECK | -0.072% | -7.9% | 2298 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00982 | 74.6% | -0.7322% | -8.0% |  |
| 2018-06-04 | NKTR@2004-01-02 | NKTR | -0.01598 | -41.8% | 0.6682% | 7.3% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.01010 | -61.8% | 0.6245% | 6.8% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00706 | 88.3% | -0.6240% | -6.8% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.01093 | 51.7% | -0.5654% | -6.2% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.01263 | -44.4% | 0.5615% | 6.1% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | -0.00972 | -54.2% | 0.5266% | 5.7% |  |
| 2021-06-28 | CVM@2004-01-02 | CVM | -0.01146 | -45.4% | 0.5207% | 5.7% |  |
| 2020-12-10 | EGHT@2004-01-02 | EGHT | -0.01409 | 34.7% | -0.4889% | -5.3% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | -0.01135 | 43.1% | -0.4888% | -5.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.23

- Top 1% of name-days: -113% of the gross P&L (48% of the absolute contributions); top 10 names: 48%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.80% against 0.69%).
- Against the market: long side -1.27% a year (Sharpe -0.68), short side 1.96% (Sharpe 0.59; positive = its names lagged the market); long share -184%. Raw: long 3.36%, short -2.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.15% | 0.09 | 0.18 |
| mid | 130% | 0.91% | 0.49 | 0.21 |
| high | -53% | -0.36% | -0.19 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NLNK@2011-11-11 | NLNK | 0.155% | 22.4% | 706 |
| OSTK@2004-01-02 | OSTK | 0.154% | 22.1% | 1391 |
| ATRA@2014-10-16 | ATRA | -0.146% | -21.1% | 906 |
| AER@2006-11-21 | AER | 0.145% | 20.9% | 1623 |
| MBI@2004-01-02 | MBI | -0.145% | -20.9% | 1623 |
| PTCT@2013-06-20 | PTCT | 0.134% | 19.3% | 1079 |
| FCX@2004-01-02 | FCX | 0.126% | 18.1% | 1603 |
| KOS@2011-05-11 | KOS | 0.116% | 16.7% | 1233 |
| ONXX@2004-01-02 |  | -0.108% | -15.6% | 381 |
| SYY@2004-01-02 | SYY | -0.100% | -14.4% | 1623 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.01677 | 73.9% | -1.2385% | -17.9% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.01369 | 74.6% | -1.0213% | -14.7% |  |
| 2013-05-06 | MBI@2004-01-02 | MBI | -0.02019 | 45.4% | -0.9159% | -13.2% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | -0.01762 | 45.9% | -0.8086% | -11.7% |  |
| 2016-10-06 | ALNY@2004-05-28 | ALNY | -0.01640 | -48.5% | 0.7952% | 11.5% |  |
| 2017-06-08 | NLNK@2011-11-11 | NLNK | -0.01912 | -41.2% | 0.7885% | 11.4% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.01474 | 51.7% | -0.7623% | -11.0% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.01751 | -40.7% | 0.7120% | 10.3% |  |
| 2017-06-30 | CARA@2014-01-31 | CARA | 0.01727 | -39.7% | -0.6853% | -9.9% |  |
| 2018-11-16 | PCG@2004-01-02 | PCG | -0.01769 | 37.5% | -0.6640% | -9.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.65 | -0.27 | -0.29 |

## Trials

Trials in this window, every evaluation counted: **43,514**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
