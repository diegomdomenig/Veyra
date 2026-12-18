# r2_fc10_cash_vs_accrual_growth__ttm

TTM version: the four-quarter change of (2 x cfo_ttm - net_income_ttm) over assets[4]; held 60 sessions from the 10-Q (FC10 c).

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.97** |
| Sharpe, gross, unsmoothed | 0.97 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.91 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.06 / 1.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -25% / 12% / 11% |
| rank IC (1 session ahead), mean | 0.0056 |
| IC information ratio, annualised | 2.51 |
| IC t-stat (Newey-West, 10 lags) | 7.14 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0056 / 7.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.08 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.97 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -1.34 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 7.7% |
| cost-model cost a year | 3.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.35% / 0.09% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 81% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.97 | 0.79 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.97 | 0.79 |
| residual Sharpe after momentum and reversal | 0.91 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 1.06 | 0.85 |
| rank IC x 100 | 0.56 | 0.54 |
| IC t-stat | 7.14 | 6.40 |
| P&L t-stat, gross, unsmoothed | 3.08 | 2.47 |
| Sharpe, gross, best-net half-life | 0.97 | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.04 |
| best-net half-life | 0 | 0 |
| style R² | 0.16 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.97 | **0.91** | 0.11 | -0.01 | 0.12 |
| unsmoothed (h0) | 0.97 | 0.91 | 0.11 | -0.01 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.08 | 0.05 | 0.01 | -0.03 | -0.07 | 0.34 | -0.00 | 0.14 | 0.07 | -0.14 | -0.15 | -0.03 | -0.07 | 0.24 | 0.16 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.15 | 0.97 | 0.22% | 0.97% | 7.7% |
| 2 | 0.08 | 0.71 | 0.11% | 0.67% | 5.3% |
| 5 | 0.06 | 0.61 | 0.09% | 0.54% | 4.3% |
| 10 | 0.06 | 0.50 | 0.08% | 0.38% | 3.0% |
| 20 | 0.03 | 0.44 | 0.04% | 0.34% | 2.7% |
| 40 | -0.01 | 0.38 | -0.01% | 0.32% | 2.5% |
| 60 | -0.05 | 0.32 | -0.08% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.56 | 0.47 | 0.46 | 0.43 | 0.42 | 0.42 | 0.43 | 0.43 | 0.42 | 0.42 | 0.41 | 0.39 | 0.39 | 0.37 | 0.36 | 0.35 | 0.35 | 0.35 | 0.32 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | 1.44 | 0.53 | 1.44 | 0.53 | 1.44 | 0.53 |
| 2013 | 0.35 | 0.81 | -0.31 | 0.81 | -0.31 | 0.81 | -0.31 |
| 2014 | 0.49 | 1.15 | 0.20 | 1.15 | 0.20 | 1.15 | 0.20 |
| 2015 | 0.45 | 0.51 | -0.51 | 0.51 | -0.51 | 0.51 | -0.51 |
| 2016 | 0.47 | 0.95 | -0.02 | 0.95 | -0.02 | 0.95 | -0.02 |
| 2017 | 0.84 | 1.53 | 0.63 | 1.53 | 0.63 | 1.53 | 0.63 |
| 2018 | 1.42 | 3.62 | 2.83 | 3.62 | 2.83 | 3.62 | 2.83 |
| 2019 | 0.12 | -1.03 | -1.99 | -1.03 | -1.99 | -1.03 | -1.99 |
| 2020 | 0.04 | -0.45 | -1.01 | -0.45 | -1.01 | -0.45 | -1.01 |
| 2021 | 0.82 | 1.72 | 1.01 | 1.72 | 1.01 | 1.72 | 1.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.97

- Top 1% of name-days: -25% of the gross P&L (12% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 1.50% against 1.44%).
- Against the market: long side 1.35% a year (Sharpe 1.01), short side 0.09% (Sharpe 0.07; positive = its names lagged the market); long share 94%. Raw: long 9.22%, short -7.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.36% | 0.41 | 0.33 |
| mid | 54% | 0.77% | 0.87 | 0.34 |
| high | 21% | 0.31% | 0.38 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.087% | 6.0% | 1831 |
| NVAX@2004-01-02 | NVAX | 0.072% | 5.0% | 878 |
| UBNT@2011-10-14 | UI | 0.050% | 3.5% | 2128 |
| BHVN@2017-05-04 | BHVN | -0.048% | -3.3% | 852 |
| BLUE@2013-06-19 | BLUE | -0.036% | -2.5% | 1710 |
| ARVN@2018-09-27 | ARVN | -0.036% | -2.5% | 456 |
| GBX@2004-01-02 | GBX | 0.035% | 2.4% | 1726 |
| IRTC@2016-10-20 | IRTC | 0.034% | 2.3% | 937 |
| SLCA@2012-02-01 | SLCA | -0.034% | -2.3% | 1531 |
| ENPH@2012-03-30 | ENPH | 0.033% | 2.3% | 901 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00131 | 281.1% | 0.3680% | 2.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00228 | 130.4% | 0.2967% | 2.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00138 | 199.7% | -0.2751% | -1.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00123 | 151.2% | 0.1863% | 1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00080 | 230.9% | 0.1839% | 1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00107 | 171.6% | -0.1837% | -1.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00140 | 130.0% | 0.1822% | 1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00117 | 145.0% | -0.1703% | -1.2% |  |
| 2018-02-12 | CSRA@2015-11-30 | CSRA | -0.00526 | 31.1% | -0.1633% | -1.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00090 | 172.2% | 0.1555% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.55 | 0.59 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **47,504**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
