# r2_fc10_cash_vs_accrual_growth__ctrl_acc

Control, the level of accruals (the old ``accruals``): -(net_income_ttm - cfo_ttm) / mean of assets now and a year ago.

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.86 / 0.86 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.89 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 29% / 13% / 7% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.78 |
| IC t-stat (Newey-West, 10 lags) | 2.43 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 2.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.97 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.51 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | 0.03 |
| annual return, net of 5 bps | 0.85% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.16% / 0.38% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.78 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.92 | 0.78 |
| residual Sharpe after momentum and reversal | 0.86 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.70 |
| rank IC x 100 | 0.21 | 0.04 |
| IC t-stat | 2.43 | 0.41 |
| P&L t-stat, gross, unsmoothed | 2.97 | 2.45 |
| Sharpe, gross, best-net half-life | 0.92 | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 | 0.49 |
| best-net half-life | 0 | 0 |
| style R² | 0.23 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.92 | **0.86** | 0.11 | -0.01 | 0.09 |
| unsmoothed (h0) | 0.92 | 0.86 | 0.11 | -0.01 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.05 | 0.26 | -0.04 | -0.03 | 0.10 | 0.24 | -0.01 | 0.03 | -0.02 | -0.24 | -0.25 | -0.33 | -0.24 | 0.18 | 0.23 | 0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.51 | 0.92 | 0.85% | 0.42% | 3.3% |
| 2 | 0.42 | 0.78 | 0.70% | 0.35% | 2.8% |
| 5 | 0.38 | 0.72 | 0.62% | 0.32% | 2.6% |
| 10 | 0.34 | 0.68 | 0.57% | 0.31% | 2.4% |
| 20 | 0.30 | 0.63 | 0.49% | 0.29% | 2.3% |
| 40 | 0.20 | 0.53 | 0.33% | 0.28% | 2.3% |
| 60 | 0.13 | 0.46 | 0.22% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.17 | 0.15 | 0.15 | 0.14 | 0.13 | 0.12 | 0.12 | 0.11 | 0.11 | 0.10 | 0.10 | 0.10 | 0.09 | 0.09 | 0.09 | 0.08 | 0.07 | 0.06 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 0.38 | -0.12 | 0.38 | -0.12 | 0.38 | -0.12 |
| 2013 | 0.11 | 1.19 | 0.62 | 1.19 | 0.62 | 1.19 | 0.62 |
| 2014 | 0.40 | 0.92 | 0.43 | 0.92 | 0.43 | 0.92 | 0.43 |
| 2015 | 0.04 | 0.74 | 0.28 | 0.74 | 0.28 | 0.74 | 0.28 |
| 2016 | -0.02 | 1.02 | 0.61 | 1.02 | 0.61 | 1.02 | 0.61 |
| 2017 | 0.43 | 1.70 | 1.27 | 1.70 | 1.27 | 1.70 | 1.27 |
| 2018 | 1.05 | 2.47 | 2.10 | 2.47 | 2.10 | 2.47 | 2.10 |
| 2019 | -0.21 | -0.31 | -0.74 | -0.31 | -0.74 | -0.31 | -0.74 |
| 2020 | 0.05 | 0.10 | -0.19 | 0.10 | -0.19 | 0.10 | -0.19 |
| 2021 | 0.26 | 1.67 | 1.25 | 1.67 | 1.25 | 1.67 | 1.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.92

- Top 1% of name-days: 29% of the gross P&L (13% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 1.42% against 1.52%).
- Against the market: long side 1.16% a year (Sharpe 0.81), short side 0.38% (Sharpe 0.34; positive = its names lagged the market); long share 75%. Raw: long 9.01%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.23% | 0.26 | 0.33 |
| mid | 55% | 0.83% | 0.94 | 0.34 |
| high | 30% | 0.46% | 0.61 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.064% | 4.2% | 2361 |
| NFLX@2004-01-02 | NFLX | -0.050% | -3.3% | 2517 |
| ADPT@2014-06-25 | ADPT | 0.049% | 3.2% | 414 |
| TTD@2016-09-21 | TTD | -0.047% | -3.1% | 1040 |
| DXCM@2005-04-14 | DXCM | 0.046% | 3.0% | 2368 |
| AMZN@2004-01-02 | AMZN | 0.043% | 2.9% | 2517 |
| AMD@2004-01-02 | AMD | -0.042% | -2.8% | 1532 |
| IMMU@2004-01-02 |  | 0.040% | 2.7% | 926 |
| RUN@2015-08-05 | RUN | -0.040% | -2.7% | 1300 |
| ICPT@2012-10-11 | ICPT | 0.040% | 2.6% | 2014 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00128 | 281.1% | 0.3598% | 2.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00178 | 199.7% | -0.3557% | -2.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00144 | 171.6% | -0.2474% | -1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00097 | 168.1% | 0.1636% | 1.1% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00162 | 95.9% | -0.1553% | -1.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00168 | 91.1% | -0.1534% | -1.0% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00165 | 92.4% | -0.1527% | -1.0% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | -0.00181 | 72.9% | -0.1317% | -0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00078 | 151.2% | 0.1176% | 0.8% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | 0.00172 | 66.0% | 0.1137% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.38 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **47,854**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
