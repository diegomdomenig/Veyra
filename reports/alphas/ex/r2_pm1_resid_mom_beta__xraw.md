# r2_pm1_resid_mom_beta__xraw

Main with raw 12-1 momentum T-stat regressed out each day.

Family PM, catalogue idea PM1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.36 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.51 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -54% / 14% / 10% |
| rank IC (1 session ahead), mean | 0.0053 |
| IC information ratio, annualised | 1.23 |
| IC t-stat (Newey-West, 10 lags) | 4.05 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0053 / 4.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.37 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 0.96% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / 0.82% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.01 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.42 | -0.03 |
| residual Sharpe after momentum and reversal | 0.36 | -0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | -0.01 |
| rank IC x 100 | 0.53 | 0.37 |
| IC t-stat | 4.05 | 2.19 |
| P&L t-stat, gross, unsmoothed | 1.37 | -0.11 |
| Sharpe, gross, best-net half-life | 0.51 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | -0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.68 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.51 | **0.36** | 0.53 | -0.01 | 0.65 |
| unsmoothed (h0) | 0.42 | 0.22 | 0.57 | -0.01 | 0.69 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.09 | 0.15 | -0.02 | 0.02 | -0.01 | 0.78 | 0.01 | 0.42 | 0.04 | -0.33 | -0.40 | -0.26 | -0.36 | 0.26 | 0.68 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.42 | -0.24% | 1.30% | 10.3% |
| 2 | 0.12 | 0.40 | 0.37% | 0.62% | 5.0% |
| 5 | 0.19 | 0.42 | 0.57% | 0.46% | 3.6% |
| 10 | 0.23 | 0.44 | 0.70% | 0.38% | 3.0% |
| 20 | 0.27 | 0.46 | 0.80% | 0.33% | 2.6% |
| 40 | 0.30 | 0.48 | 0.88% | 0.30% | 2.4% |
| 60 | 0.33 | 0.51 | 0.96% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.53 | 0.51 | 0.51 | 0.51 | 0.52 | 0.52 | 0.52 | 0.53 | 0.53 | 0.52 | 0.53 | 0.52 | 0.51 | 0.51 | 0.51 | 0.52 | 0.51 | 0.50 | 0.49 | 0.48 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 0.78 | 0.54 | 0.20 | -0.47 | 0.78 | 0.54 |
| 2013 | 0.16 | 0.87 | 0.60 | 0.53 | -0.19 | 0.87 | 0.60 |
| 2014 | 0.27 | 0.81 | 0.55 | 0.36 | -0.31 | 0.81 | 0.55 |
| 2015 | 1.61 | 1.38 | 1.27 | 1.45 | 1.13 | 1.38 | 1.27 |
| 2016 | 0.07 | -1.39 | -1.57 | -0.86 | -1.44 | -1.39 | -1.57 |
| 2017 | 0.79 | -0.36 | -0.58 | 0.43 | -0.13 | -0.36 | -0.58 |
| 2018 | 0.96 | 1.04 | 0.84 | 1.09 | 0.50 | 1.04 | 0.84 |
| 2019 | -0.05 | -0.62 | -0.79 | -0.76 | -1.28 | -0.62 | -0.79 |
| 2020 | 0.57 | 1.26 | 1.08 | 0.28 | -0.07 | 1.26 | 1.08 |
| 2021 | 0.58 | 0.99 | 0.78 | 0.99 | 0.49 | 0.99 | 0.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.51

- Top 1% of name-days: -54% of the gross P&L (14% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 1.50% against 1.50%).
- Against the market: long side 0.70% a year (Sharpe 0.49), short side 0.82% (Sharpe 0.45; positive = its names lagged the market); long share 46%. Raw: long 8.56%, short -7.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.35% | 0.32 | 0.31 |
| mid | 50% | 0.75% | 0.55 | 0.34 |
| high | 27% | 0.40% | 0.34 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BCEI@2011-12-15 |  | 0.042% | 2.8% | 1590 |
| TRWH@2019-03-29 | BALY | -0.039% | -2.6% | 442 |
| WLT@2004-01-02 | WLT | 0.039% | 2.6% | 670 |
| BRY@2018-07-26 | BRY | 0.036% | 2.4% | 41 |
| ODFL@2004-01-02 | ODFL | 0.036% | 2.4% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.034% | 2.3% | 2517 |
| MNRL@2019-04-18 | MNRL | -0.033% | -2.2% | 442 |
| CWEI@2004-01-02 |  | -0.033% | -2.2% | 1340 |
| MPWR@2004-11-19 | MPWR | 0.032% | 2.2% | 2517 |
| HOME@2016-08-04 |  | 0.032% | 2.1% | 670 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00131 | 199.7% | 0.2613% | 1.7% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00303 | 75.0% | -0.2274% | -1.5% |  |
| 2016-01-11 | TMSTw@2014-06-19 | TMST | -0.00312 | -41.2% | 0.1284% | 0.9% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00150 | 85.2% | -0.1277% | -0.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00085 | 146.0% | -0.1248% | -0.8% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00166 | 69.2% | 0.1150% | 0.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00098 | 110.5% | -0.1086% | -0.7% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00125 | 86.9% | 0.1086% | 0.7% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00142 | 76.2% | -0.1083% | -0.7% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | -0.00209 | 51.3% | -0.1072% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.42

- Top 1% of name-days: -85% of the gross P&L (13% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 1.23% against 1.31%).
- Against the market: long side 0.65% a year (Sharpe 0.44), short side 0.66% (Sharpe 0.35; positive = its names lagged the market); long share 50%. Raw: long 8.51%, short -7.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.17% | 0.15 | 0.31 |
| mid | 59% | 0.77% | 0.55 | 0.34 |
| high | 28% | 0.37% | 0.29 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WLT@2004-01-02 | WLT | 0.044% | 3.3% | 670 |
| BCEI@2011-12-15 |  | 0.040% | 3.1% | 1590 |
| ABFS@2004-01-02 | ARCB | 0.038% | 2.9% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.036% | 2.7% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.035% | 2.7% | 2517 |
| TRWH@2019-03-29 | BALY | -0.035% | -2.7% | 442 |
| SCST@2004-01-02 | SAIA | 0.035% | 2.7% | 2517 |
| CLF@2004-01-02 | CLF | 0.035% | 2.7% | 2223 |
| LNG@2004-01-02 | LNG | 0.035% | 2.7% | 2517 |
| LL@2007-11-09 | LL | 0.034% | 2.6% | 2075 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00103 | 199.7% | 0.2065% | 1.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00138 | 146.0% | -0.2009% | -1.5% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00197 | 75.0% | -0.1479% | -1.1% |  |
| 2014-11-28 | EXXI@2007-08-01 | EXXI | -0.00329 | -36.7% | 0.1206% | 0.9% |  |
| 2016-01-11 | TMSTw@2014-06-19 | TMST | -0.00282 | -41.2% | 0.1162% | 0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00057 | 193.5% | -0.1109% | -0.8% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.00176 | -61.9% | 0.1087% | 0.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00143 | 74.6% | 0.1063% | 0.8% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00132 | 76.2% | -0.1003% | -0.8% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | -0.00191 | 51.3% | -0.0980% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.66 | 0.63 |

## Trials

Trials in this window, every evaluation counted: **8,766**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
