# r2_sh3_svr_band_decomposition__slow_21_168

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; slow band with a faster edge: -(E21 - E168).

Family SH, catalogue idea SH3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.13** |
| Sharpe, gross, unsmoothed | 1.13 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.98 / 0.98 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.29 / 1.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 34% / 11% / 3% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.19 |
| IC t-stat (Newey-West, 10 lags) | 0.57 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.49 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.06 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | 0.60 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 0.76% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / 0.83% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.13 | 0.87 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.13 | 0.87 |
| residual Sharpe after momentum and reversal | 0.98 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 1.29 | 0.99 |
| rank IC x 100 | 0.04 | 0.08 |
| IC t-stat | 0.57 | 1.00 |
| P&L t-stat, gross, unsmoothed | 3.49 | 2.70 |
| Sharpe, gross, best-net half-life | 1.06 | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 | 0.38 |
| best-net half-life | 60 | 40 |
| style R² | 0.10 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.13 | **0.98** | 0.03 | 0.06 | 0.04 |
| unsmoothed (h0) | 1.13 | 0.98 | 0.03 | 0.06 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.03 | 0.04 | -0.01 | 0.02 | 0.12 | 0.05 | -0.17 | -0.10 | 0.10 | -0.07 | 0.02 | -0.05 | 0.03 | 0.07 | 0.10 | 0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.04 | 1.13 | 0.05% | 1.14% | 9.0% |
| 2 | 0.30 | 1.05 | 0.37% | 0.70% | 5.6% |
| 5 | 0.40 | 1.05 | 0.50% | 0.55% | 4.4% |
| 10 | 0.47 | 1.05 | 0.58% | 0.46% | 3.7% |
| 20 | 0.55 | 1.06 | 0.68% | 0.39% | 3.1% |
| 40 | 0.60 | 1.08 | 0.76% | 0.35% | 2.7% |
| 60 | 0.60 | 1.06 | 0.76% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.03 | 0.03 | 0.03 | 0.04 | 0.04 | 0.04 | 0.04 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.06 | 0.06 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 1.77 | 0.19 | 1.77 | 0.19 | 1.93 | 1.40 |
| 2013 | 0.21 | 1.06 | -0.65 | 1.06 | -0.65 | -0.34 | -0.93 |
| 2014 | 0.62 | 2.83 | 1.45 | 2.83 | 1.45 | 1.35 | 0.83 |
| 2015 | -0.23 | -0.63 | -1.92 | -0.63 | -1.92 | -1.18 | -1.74 |
| 2016 | 0.08 | 1.82 | 0.66 | 1.82 | 0.66 | 2.26 | 1.79 |
| 2017 | 0.01 | 2.18 | 0.91 | 2.18 | 0.91 | 2.55 | 2.07 |
| 2018 | -0.11 | 0.75 | -0.45 | 0.75 | -0.45 | 0.69 | 0.20 |
| 2019 | -0.12 | 0.14 | -0.97 | 0.14 | -0.97 | 1.09 | 0.59 |
| 2020 | 0.05 | 0.61 | 0.02 | 0.61 | 0.02 | 0.33 | 0.01 |
| 2021 | -0.13 | 1.88 | 0.91 | 1.88 | 0.91 | 2.17 | 1.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.13

- Top 1% of name-days: 34% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.29 (return a year 1.60% against 1.44%).
- Against the market: long side 0.78% a year (Sharpe 1.12), short side 0.67% (Sharpe 0.97; positive = its names lagged the market); long share 54%. Raw: long 8.64%, short -7.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.08% | -0.10 | 0.35 |
| mid | 52% | 0.75% | 0.94 | 0.34 |
| high | 53% | 0.76% | 1.20 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.038% | -2.6% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.028% | -1.9% | 1574 |
| DDS@2004-01-02 | DDS | 0.027% | 1.9% | 2517 |
| IMMU@2004-01-02 |  | 0.027% | 1.9% | 926 |
| X@2004-01-02 | X | 0.026% | 1.8% | 2517 |
| AGIO@2013-07-24 | AGIO | 0.025% | 1.7% | 1868 |
| HEES@2006-01-31 | HEES | 0.025% | 1.7% | 2412 |
| CD@2004-01-02 | CAR | -0.023% | -1.6% | 2517 |
| OMI@2004-01-02 | OMI | 0.023% | 1.6% | 2367 |
| ESPR@2013-06-26 | ESPR | -0.023% | -1.6% | 1762 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00077 | 281.1% | -0.2165% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00107 | 193.5% | -0.2061% | -1.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00053 | 295.4% | -0.1574% | -1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00087 | 170.8% | 0.1491% | 1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00096 | 145.0% | -0.1396% | -1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00057 | 230.9% | 0.1318% | 0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00108 | 121.7% | -0.1315% | -0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00076 | 171.6% | -0.1305% | -0.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00103 | 110.5% | -0.1136% | -0.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00098 | 109.7% | -0.1072% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | 0.08 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **25,160**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
