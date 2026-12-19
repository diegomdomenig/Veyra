# r2_pa60_ll_dimson_multilag__agg_etf

PA60 with the stock's sector or industry ETF e*(i) net of market as the aggregate (lags 2-4).

Family PX-A, catalogue idea PA60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.60 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.67 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 12% / 14% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.28 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 1.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | -12.17 |
| Sharpe, net, traded one session later | -1.85 |
| Sharpe, net of the cost model ($100M) | -4.54 |
| annual return, net of 5 bps | -2.37% |
| daily turnover | 18.5% |
| cost-model cost a year | 6.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.05% / 0.16% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.79 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.66 | 0.79 |
| residual Sharpe after momentum and reversal | 0.60 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.79 |
| rank IC x 100 | 0.07 | 0.14 |
| IC t-stat | 1.28 | 1.87 |
| P&L t-stat, gross, unsmoothed | 1.83 | 2.24 |
| Sharpe, gross, best-net half-life | 0.14 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.57 | -1.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.66 | **0.60** | -0.01 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.66 | 0.60 | -0.01 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.07 | -0.09 | -0.00 | 0.04 | -0.06 | 0.07 | 0.01 | 0.02 | -0.00 | 0.01 | -0.02 | 0.00 | -0.07 | -0.03 | 0.05 | -1.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -12.17 | 0.66 | -15.82% | 16.42% | 130.3% |
| 2 | -7.31 | 0.36 | -10.22% | 10.48% | 83.2% |
| 5 | -5.40 | 0.14 | -7.39% | 7.33% | 58.2% |
| 10 | -3.94 | 0.14 | -5.39% | 5.34% | 42.4% |
| 20 | -2.76 | 0.15 | -3.86% | 3.82% | 30.3% |
| 40 | -1.95 | 0.11 | -2.85% | 2.76% | 21.9% |
| 60 | -1.57 | 0.14 | -2.37% | 2.33% | 18.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.00 | -0.01 | -0.03 | -0.02 | -0.12 | 0.02 | 0.03 | -0.07 | 0.01 | -0.04 | 0.09 | 0.06 | -0.02 | -0.09 | 0.01 | -0.00 | 0.03 | 0.03 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 0.25 | -15.56 | 0.25 | -15.56 | 1.36 | -0.97 |
| 2013 | -0.01 | -0.51 | -19.85 | -0.51 | -19.85 | 1.74 | 0.25 |
| 2014 | 0.13 | 1.62 | -14.00 | 1.62 | -14.00 | -0.82 | -2.67 |
| 2015 | -0.20 | 0.17 | -14.61 | 0.17 | -14.61 | 0.35 | -1.30 |
| 2016 | 0.07 | 0.10 | -12.69 | 0.10 | -12.69 | -0.03 | -1.92 |
| 2017 | 0.08 | 0.11 | -16.04 | 0.11 | -16.04 | -1.42 | -3.51 |
| 2018 | 0.02 | -0.71 | -17.26 | -0.71 | -17.26 | -2.32 | -4.21 |
| 2019 | 0.10 | 1.29 | -12.25 | 1.29 | -12.25 | 0.78 | -0.86 |
| 2020 | 0.40 | 2.20 | -4.74 | 2.20 | -4.74 | 0.14 | -1.00 |
| 2021 | 0.10 | 0.38 | -12.42 | 0.38 | -12.42 | 1.23 | -0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.66

- Top 1% of name-days: 36% of the gross P&L (12% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 0.84% against 0.85%).
- Against the market: long side 0.56% a year (Sharpe 0.67), short side 0.28% (Sharpe 0.34; positive = its names lagged the market); long share 67%. Raw: long 8.45%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 0.40% | 0.52 | 0.33 |
| mid | 29% | 0.25% | 0.32 | 0.33 |
| high | 23% | 0.20% | 0.28 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WYNN@2004-01-02 | WYNN | 0.032% | 3.7% | 2517 |
| NVRO@2014-11-06 | NVRO | 0.032% | 3.7% | 1424 |
| ANF@2004-01-02 | ANF | 0.030% | 3.5% | 2517 |
| CIR@2004-01-02 | CIR | 0.028% | 3.4% | 2454 |
| APYw@2018-04-27 |  | 0.028% | 3.3% | 148 |
| MGNX@2013-10-10 | MGNX | -0.028% | -3.3% | 1375 |
| AMHC@2004-01-02 | TVTY | 0.027% | 3.2% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.025% | -3.0% | 2512 |
| CSTM@2013-05-23 | CSTM | 0.025% | 3.0% | 1443 |
| TDSC@2004-01-02 | DDD | -0.025% | -3.0% | 2432 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00088 | 295.4% | 0.2597% | 3.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00099 | 230.9% | -0.2296% | -2.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00109 | 193.5% | 0.2110% | 2.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00083 | 170.8% | -0.1424% | -1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00092 | 151.2% | -0.1386% | -1.6% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00135 | 88.3% | -0.1192% | -1.4% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.00192 | 60.8% | -0.1170% | -1.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00090 | 121.7% | 0.1100% | 1.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00088 | 120.1% | -0.1058% | -1.2% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00121 | -85.4% | -0.1029% | -1.2% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | -0.03 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **90,603**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
