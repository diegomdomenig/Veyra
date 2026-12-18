# r2_pr37_max_on_vs_id

Minus (intraday MAX ⟂ overnight MAX): 5 largest in 21 sessions over own std 63.

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.02 / -0.19 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.57 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -6% / 12% / -0% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 1.50 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.06 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.36 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -1.16 |
| annual return, net of 5 bps | -0.60% |
| daily turnover | 10.0% |
| cost-model cost a year | 3.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / 0.48% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.35 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.43 | 0.33 |
| residual Sharpe after momentum and reversal | 0.02 | -0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.38 |
| rank IC x 100 | 0.15 | 0.10 |
| IC t-stat | 1.50 | 0.86 |
| P&L t-stat, gross, unsmoothed | 1.06 | 0.91 |
| Sharpe, gross, best-net half-life | 0.44 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.23 |
| best-net half-life | 5 | 5 |
| style R² | 0.35 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.49 | **0.02** | -0.00 | 0.36 | 0.37 |
| unsmoothed (h0) | 0.43 | -0.19 | 0.02 | 0.47 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.10 | -0.06 | -0.09 | 0.07 | 0.23 | -0.06 | -0.46 | 0.01 | -0.18 | 0.09 | 0.17 | 0.16 | 0.15 | 0.03 | 0.35 | -1.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.86 | 0.43 | -2.15% | 2.97% | 23.5% |
| 2 | -0.36 | 0.49 | -0.80% | 1.63% | 13.0% |
| 5 | -0.29 | 0.44 | -0.60% | 1.26% | 10.0% |
| 10 | -0.35 | 0.29 | -0.71% | 1.05% | 8.3% |
| 20 | -0.50 | 0.03 | -1.05% | 0.87% | 6.9% |
| 40 | -0.66 | -0.24 | -1.52% | 0.72% | 5.7% |
| 60 | -0.75 | -0.38 | -1.81% | 0.65% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.14 | 0.16 | 0.16 | 0.18 | 0.13 | 0.10 | 0.09 | 0.08 | 0.05 | 0.07 | 0.01 | -0.01 | -0.02 | -0.01 | -0.00 | -0.04 | -0.04 | -0.08 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 1.52 | -0.06 | 1.48 | -1.16 | 1.76 | 0.52 |
| 2013 | 0.11 | -0.71 | -2.45 | -0.46 | -3.52 | -0.92 | -2.23 |
| 2014 | 0.43 | 0.62 | -0.90 | 0.52 | -1.92 | 0.11 | -1.14 |
| 2015 | 0.02 | 0.65 | -0.64 | 0.32 | -1.89 | 0.77 | -0.26 |
| 2016 | 0.47 | 0.77 | -0.38 | 0.70 | -1.22 | 0.56 | -0.35 |
| 2017 | 0.29 | -0.54 | -2.00 | -0.12 | -2.54 | -0.68 | -1.83 |
| 2018 | -0.52 | -1.99 | -3.25 | -2.00 | -4.16 | -1.72 | -2.68 |
| 2019 | 0.35 | 1.50 | 0.28 | 0.63 | -1.54 | 1.21 | 0.22 |
| 2020 | 0.19 | 1.13 | 0.76 | 1.25 | 0.71 | 1.10 | 0.77 |
| 2021 | -0.13 | 0.88 | 0.04 | 0.47 | -0.87 | 1.02 | 0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.49

- Top 1% of name-days: -6% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.24% against 1.09%).
- Against the market: long side 0.62% a year (Sharpe 0.55), short side 0.52% (Sharpe 0.41; positive = its names lagged the market); long share 54%. Raw: long 8.44%, short -7.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.50% | 0.54 | 0.34 |
| mid | 51% | 0.55% | 0.56 | 0.34 |
| high | 3% | 0.03% | 0.03 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | 0.038% | 3.5% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.035% | -3.3% | 2014 |
| OSTK@2004-01-02 | OSTK | -0.033% | -3.0% | 2181 |
| PTCT@2013-06-20 | PTCT | 0.030% | 2.8% | 1826 |
| SRNE@2013-10-25 | SRNE | 0.028% | 2.6% | 885 |
| FOSL@2004-01-02 | FOSL | -0.027% | -2.5% | 2053 |
| LXU@2004-01-02 | LXU | -0.027% | -2.4% | 1592 |
| ECYT@2011-02-04 |  | 0.026% | 2.4% | 985 |
| MWK@2019-06-12 | ATER | -0.026% | -2.4% | 169 |
| ECPG@2004-01-02 | ECPG | 0.025% | 2.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00090 | 281.1% | -0.2525% | -2.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00098 | 230.9% | -0.2256% | -2.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00062 | 295.4% | -0.1834% | -1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00095 | 171.6% | 0.1628% | 1.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00093 | 172.2% | -0.1603% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00080 | 193.5% | -0.1556% | -1.4% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.00219 | 60.8% | -0.1335% | -1.2% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00187 | 65.2% | -0.1221% | -1.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00061 | 199.7% | -0.1212% | -1.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00137 | 87.7% | -0.1204% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.43

- Top 1% of name-days: -14% of the gross P&L (12% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.25% against 1.07%).
- Against the market: long side 0.60% a year (Sharpe 0.48), short side 0.51% (Sharpe 0.36; positive = its names lagged the market); long share 54%. Raw: long 8.43%, short -7.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.39% | 0.39 | 0.34 |
| mid | 60% | 0.65% | 0.60 | 0.34 |
| high | 3% | 0.04% | 0.03 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.036% | -3.4% | 2014 |
| TGI@2004-01-02 | TGI | 0.033% | 3.1% | 2517 |
| OSTK@2004-01-02 | OSTK | -0.030% | -2.8% | 2181 |
| MWK@2019-06-12 | ATER | -0.029% | -2.7% | 169 |
| MGNX@2013-10-10 | MGNX | -0.028% | -2.6% | 1742 |
| GLNG@2004-01-02 | GLNG | 0.027% | 2.5% | 2517 |
| SRNE@2013-10-25 | SRNE | 0.026% | 2.4% | 885 |
| ADS@2004-01-02 | ADS | -0.024% | -2.2% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.024% | 2.2% | 1826 |
| SHAK@2015-01-30 | SHAK | -0.024% | -2.2% | 1491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00098 | 281.1% | -0.2758% | -2.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00090 | 230.9% | -0.2068% | -1.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00107 | 172.2% | -0.1851% | -1.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00055 | 295.4% | -0.1610% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00082 | 193.5% | -0.1579% | -1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00084 | 171.6% | 0.1441% | 1.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00101 | 121.7% | 0.1231% | 1.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00057 | 199.7% | -0.1145% | -1.1% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00198 | 55.7% | -0.1103% | -1.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00124 | 87.7% | -0.1086% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.19 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **17,950**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
