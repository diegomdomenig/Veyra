# r2_pm33_hi52_recency__px_s21_w504

Recency of the 504-session price-only closing high as of t-22.

Family PM, catalogue idea PM33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.29 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.53 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -23% / 12% / 16% |
| rank IC (1 session ahead), mean | 0.0075 |
| IC information ratio, annualised | 1.49 |
| IC t-stat (Newey-West, 10 lags) | 4.81 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0074 / 4.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.68 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 0.72% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / 0.47% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.25 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.51 | 0.25 |
| residual Sharpe after momentum and reversal | 0.29 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.29 |
| rank IC x 100 | 0.75 | 0.98 |
| IC t-stat | 4.81 | 4.80 |
| P&L t-stat, gross, unsmoothed | 1.68 | 0.78 |
| Sharpe, gross, best-net half-life | 0.47 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.07 |
| best-net half-life | 5 | 5 |
| style R² | 0.81 | 0.85 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.51 | **0.29** | 0.57 | 0.04 | 0.82 |
| unsmoothed (h0) | 0.51 | 0.29 | 0.57 | 0.04 | 0.82 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.10 | 0.11 | 0.02 | -0.03 | -0.04 | 0.84 | -0.05 | 0.49 | 0.16 | -0.37 | -0.36 | -0.25 | -0.29 | 0.29 | 0.81 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.17 | 0.51 | 0.49% | 0.71% | 5.7% |
| 2 | 0.24 | 0.49 | 0.70% | 0.47% | 3.7% |
| 5 | 0.25 | 0.47 | 0.72% | 0.39% | 3.1% |
| 10 | 0.23 | 0.44 | 0.67% | 0.35% | 2.7% |
| 20 | 0.20 | 0.39 | 0.57% | 0.31% | 2.5% |
| 40 | 0.20 | 0.38 | 0.57% | 0.29% | 2.3% |
| 60 | 0.22 | 0.40 | 0.64% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.75 | 0.74 | 0.73 | 0.74 | 0.73 | 0.73 | 0.74 | 0.75 | 0.75 | 0.73 | 0.73 | 0.72 | 0.73 | 0.73 | 0.72 | 0.73 | 0.72 | 0.72 | 0.70 | 0.69 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | -0.13 | -0.52 | -0.13 | -0.52 | -0.04 | -0.34 |
| 2013 | 0.48 | 0.55 | -0.18 | 0.55 | -0.18 | 0.51 | 0.13 |
| 2014 | 0.38 | -0.07 | -0.62 | -0.07 | -0.62 | -0.22 | -0.56 |
| 2015 | 1.49 | 1.56 | 1.26 | 1.56 | 1.26 | 1.53 | 1.32 |
| 2016 | -0.19 | -1.15 | -1.42 | -1.15 | -1.42 | -1.22 | -1.43 |
| 2017 | 1.16 | 1.44 | 0.96 | 1.44 | 0.96 | 1.40 | 1.11 |
| 2018 | 0.83 | 0.69 | 0.34 | 0.69 | 0.34 | 0.68 | 0.46 |
| 2019 | 0.51 | -0.26 | -0.49 | -0.26 | -0.49 | -0.29 | -0.48 |
| 2020 | 1.03 | 0.72 | 0.50 | 0.72 | 0.50 | 0.73 | 0.56 |
| 2021 | 1.39 | 1.40 | 1.07 | 1.40 | 1.07 | 1.32 | 1.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.51

- Top 1% of name-days: -23% of the gross P&L (12% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.49% against 1.45%).
- Against the market: long side 0.97% a year (Sharpe 0.53), short side 0.47% (Sharpe 0.37; positive = its names lagged the market); long share 67%. Raw: long 8.83%, short -7.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.22% | 0.24 | 0.34 |
| mid | 51% | 0.74% | 0.55 | 0.34 |
| high | 34% | 0.49% | 0.37 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.033% | 2.3% | 695 |
| CD@2004-01-02 | CAR | 0.031% | 2.1% | 2517 |
| AEGR@2010-10-22 | AEGR | 0.030% | 2.1% | 817 |
| RUN@2015-08-05 | RUN | 0.029% | 2.0% | 1189 |
| TREE@2008-08-21 | TREE | 0.029% | 2.0% | 1742 |
| SDRL@2010-04-15 | SDRL | 0.029% | 2.0% | 1151 |
| PENN@2004-01-02 | PENN | 0.028% | 1.9% | 2517 |
| WTW@2004-01-02 | WW | 0.027% | 1.9% | 2411 |
| X@2004-01-02 | X | -0.026% | -1.8% | 2517 |
| IMMU@2004-01-02 |  | 0.026% | 1.8% | 926 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00105 | 199.7% | -0.2100% | -1.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00131 | 140.1% | 0.1832% | 1.3% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00117 | 97.6% | -0.1137% | -0.8% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00125 | 83.4% | 0.1044% | 0.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00105 | 98.0% | 0.1025% | 0.7% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00157 | 65.2% | -0.1020% | -0.7% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00142 | 70.5% | 0.1002% | 0.7% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00090 | 108.3% | 0.0980% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00050 | 193.5% | -0.0973% | -0.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00080 | 112.4% | -0.0901% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.61 | 0.69 | 0.99 |

## Trials

Trials in this window, every evaluation counted: **28,352**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
