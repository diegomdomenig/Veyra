# r2_fc10_cash_vs_accrual_growth__raw

The unscaled change SD4(y) of the main score (no own-history scaling); held 60 sessions.

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.61 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.85 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -48% / 12% / -20% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 2.22 |
| IC t-stat (Newey-West, 10 lags) | 6.62 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0041 / 6.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.19 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / 0.01% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 81% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.59 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.71 | 0.59 |
| residual Sharpe after momentum and reversal | 0.61 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.72 |
| rank IC x 100 | 0.41 | 0.39 |
| IC t-stat | 6.62 | 6.05 |
| P&L t-stat, gross, unsmoothed | 2.19 | 1.84 |
| Sharpe, gross, best-net half-life | 0.52 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | -0.07 |
| best-net half-life | 40 | 40 |
| style R² | 0.10 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.71 | **0.61** | 0.07 | 0.01 | 0.06 |
| unsmoothed (h0) | 0.71 | 0.61 | 0.07 | 0.01 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.05 | 0.03 | -0.03 | -0.01 | -0.09 | 0.26 | -0.01 | 0.06 | 0.04 | -0.05 | -0.08 | -0.05 | -0.07 | 0.14 | 0.10 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.71 | -0.35% | 1.02% | 8.1% |
| 2 | -0.36 | 0.42 | -0.47% | 0.76% | 6.0% |
| 5 | -0.31 | 0.36 | -0.41% | 0.65% | 5.1% |
| 10 | -0.23 | 0.33 | -0.31% | 0.50% | 3.9% |
| 20 | -0.07 | 0.44 | -0.10% | 0.44% | 3.5% |
| 40 | 0.06 | 0.52 | 0.08% | 0.40% | 3.2% |
| 60 | 0.03 | 0.46 | 0.05% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.30 | 0.26 | 0.25 | 0.24 | 0.24 | 0.24 | 0.25 | 0.25 | 0.25 | 0.24 | 0.22 | 0.24 | 0.24 | 0.23 | 0.24 | 0.22 | 0.21 | 0.20 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | 1.60 | 0.51 | 1.60 | 0.51 | 2.15 | 1.58 |
| 2013 | 0.36 | 0.41 | -0.83 | 0.41 | -0.83 | 0.16 | -0.39 |
| 2014 | 0.46 | 1.26 | 0.22 | 1.26 | 0.22 | 0.78 | 0.27 |
| 2015 | 0.31 | 0.54 | -0.54 | 0.54 | -0.54 | -0.37 | -0.89 |
| 2016 | 0.60 | 1.20 | 0.09 | 1.20 | 0.09 | 0.39 | -0.13 |
| 2017 | 0.60 | 1.59 | 0.52 | 1.59 | 0.52 | 1.93 | 1.50 |
| 2018 | 0.58 | 2.22 | 1.12 | 2.22 | 1.12 | 1.80 | 1.29 |
| 2019 | 0.11 | 0.75 | -0.41 | 0.75 | -0.41 | 1.40 | 0.92 |
| 2020 | -0.15 | -1.97 | -2.60 | -1.97 | -2.60 | -2.79 | -3.13 |
| 2021 | 0.63 | 1.73 | 0.82 | 1.73 | 0.82 | 1.93 | 1.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.71

- Top 1% of name-days: -48% of the gross P&L (12% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 1.03% against 0.92%).
- Against the market: long side 0.92% a year (Sharpe 0.78), short side -0.01% (Sharpe -0.01; positive = its names lagged the market); long share 101%. Raw: long 8.79%, short -7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 0.56% | 0.72 | 0.34 |
| mid | 17% | 0.16% | 0.20 | 0.34 |
| high | 22% | 0.21% | 0.29 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.084% | -9.1% | 2087 |
| NVAX@2004-01-02 | NVAX | 0.064% | 7.0% | 878 |
| ITCI@2014-01-31 | ITCI | -0.045% | -4.9% | 1441 |
| MGNX@2013-10-10 | MGNX | -0.043% | -4.7% | 1562 |
| CLF@2004-01-02 | CLF | -0.043% | -4.7% | 2000 |
| CARA@2014-01-31 | CARA | 0.038% | 4.1% | 1220 |
| GDP@2004-01-02 | GDP | -0.037% | -4.1% | 693 |
| FLGT@2016-09-29 | FLGT | -0.035% | -3.8% | 403 |
| ESPR@2013-06-26 | ESPR | -0.034% | -3.7% | 1598 |
| WKHS@2016-01-07 | WKHS | 0.033% | 3.6% | 340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00319 | 103.9% | -0.3311% | -3.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00111 | 230.9% | -0.2568% | -2.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00172 | 130.4% | -0.2248% | -2.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00117 | 171.6% | -0.2010% | -2.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00149 | 134.8% | -0.2009% | -2.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00065 | 295.4% | 0.1911% | 2.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00095 | 193.5% | -0.1840% | -2.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00101 | 168.1% | 0.1698% | 1.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00106 | 151.2% | 0.1601% | 1.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00132 | 110.5% | 0.1456% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.33 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **47,588**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
