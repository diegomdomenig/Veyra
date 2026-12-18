# r2_pr37_max_on_vs_id__on_trim

Minus overnight MAX from the 2nd to 6th largest gaps (no single event).

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.70 / 0.70 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.70 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 12% / -7% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.51 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.12 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.83 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | 0.24% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / 0.62% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.18 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.67 | 0.18 |
| residual Sharpe after momentum and reversal | 0.70 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.70 | 0.15 |
| rank IC x 100 | 0.04 | -0.23 |
| IC t-stat | 0.51 | -2.00 |
| P&L t-stat, gross, unsmoothed | 2.12 | 0.60 |
| Sharpe, gross, best-net half-life | 0.54 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | -0.23 |
| best-net half-life | 20 | 10 |
| style R² | 0.26 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.67 | **0.70** | -0.04 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.67 | 0.70 | -0.04 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.34 | -0.25 | -0.16 | 0.11 | -0.02 | 0.13 | -0.22 | 0.08 | 0.08 | -0.03 | -0.07 | -0.12 | -0.02 | -0.08 | 0.06 | 0.26 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.83 | 0.67 | -1.50% | 2.46% | 19.5% |
| 2 | -0.19 | 0.65 | -0.35% | 1.31% | 10.4% |
| 5 | 0.01 | 0.65 | 0.03% | 0.96% | 7.6% |
| 10 | 0.11 | 0.62 | 0.22% | 0.76% | 6.0% |
| 20 | 0.12 | 0.54 | 0.24% | 0.60% | 4.7% |
| 40 | 0.08 | 0.43 | 0.16% | 0.48% | 3.8% |
| 60 | 0.05 | 0.38 | 0.10% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.03 | 0.02 | 0.02 | 0.02 | 0.02 | 0.03 | 0.06 | 0.07 | 0.03 | 0.03 | 0.01 | 0.01 | -0.00 | 0.01 | 0.01 | 0.01 | -0.01 | -0.02 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 0.08 | -2.10 | 0.08 | -2.10 | 0.52 | -0.04 |
| 2013 | 0.13 | 0.82 | -1.35 | 0.82 | -1.35 | 1.24 | 0.65 |
| 2014 | 0.35 | 2.39 | 0.26 | 2.39 | 0.26 | 2.32 | 1.77 |
| 2015 | 0.07 | 1.78 | -0.29 | 1.78 | -0.29 | 1.23 | 0.60 |
| 2016 | -0.39 | -0.39 | -1.91 | -0.39 | -1.91 | -0.66 | -1.07 |
| 2017 | -0.07 | 0.35 | -1.66 | 0.35 | -1.66 | 0.68 | 0.17 |
| 2018 | 0.24 | 2.84 | 0.83 | 2.84 | 0.83 | 3.28 | 2.73 |
| 2019 | -0.29 | -1.34 | -3.30 | -1.34 | -3.30 | 0.27 | -0.33 |
| 2020 | 0.75 | 1.80 | 0.93 | 1.80 | 0.93 | 0.13 | -0.14 |
| 2021 | -0.42 | -0.87 | -2.00 | -0.87 | -2.00 | -0.70 | -1.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.67

- Top 1% of name-days: 19% of the gross P&L (12% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 1.24% against 1.21%).
- Against the market: long side 0.49% a year (Sharpe 0.50), short side 0.76% (Sharpe 0.68; positive = its names lagged the market); long share 39%. Raw: long 8.33%, short -7.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | -0.02% | -0.02 | 0.34 |
| mid | 56% | 0.68% | 0.75 | 0.34 |
| high | 46% | 0.56% | 0.61 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.052% | -4.3% | 2285 |
| OSTK@2004-01-02 | OSTK | -0.036% | -3.0% | 2181 |
| MGNX@2013-10-10 | MGNX | 0.035% | 2.9% | 1742 |
| SGMO@2004-01-02 | SGMO | -0.031% | -2.6% | 1890 |
| ASF@2004-01-02 | NSP | -0.030% | -2.5% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.030% | 2.4% | 1951 |
| WFR@2004-01-02 | SUNE | 0.027% | 2.2% | 671 |
| STMP@2004-01-02 |  | 0.027% | 2.2% | 2469 |
| ASPS@2009-08-10 | ASPS | -0.026% | -2.2% | 2223 |
| IPOA@2017-09-29 | SPCE | -0.026% | -2.2% | 545 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00142 | 193.5% | -0.2743% | -2.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00117 | 172.2% | -0.2019% | -1.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00065 | 295.4% | 0.1907% | 1.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00117 | 146.0% | -0.1701% | -1.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00169 | 95.2% | -0.1613% | -1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00094 | 170.8% | -0.1604% | -1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00091 | 171.6% | 0.1559% | 1.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00112 | 119.6% | -0.1335% | -1.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00117 | 110.5% | -0.1289% | -1.1% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | -0.00267 | 47.2% | -0.1258% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | -0.02 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **19,042**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
