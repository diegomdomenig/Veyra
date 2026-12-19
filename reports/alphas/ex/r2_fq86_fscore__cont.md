# r2_fq86_fscore__cont

Continuous F-score: mean cross-sectional rank of the nine quantities behind the checks, at least 6 present (variant d).

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.24 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.55 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -211% / 12% / -6% |
| rank IC (1 session ahead), mean | 0.0072 |
| IC information ratio, annualised | 2.59 |
| IC t-stat (Newey-West, 10 lags) | 7.79 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0072 / 7.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.20 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.02 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | 0.04% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / 0.16% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.05 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.38 | 0.05 |
| residual Sharpe after momentum and reversal | 0.24 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.20 |
| rank IC x 100 | 0.72 | 0.88 |
| IC t-stat | 7.79 | 6.66 |
| P&L t-stat, gross, unsmoothed | 1.20 | 0.16 |
| Sharpe, gross, best-net half-life | 0.38 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | -0.17 |
| best-net half-life | 0 | 0 |
| style R² | 0.43 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.38 | **0.24** | 0.19 | -0.00 | 0.21 |
| unsmoothed (h0) | 0.38 | 0.24 | 0.19 | -0.00 | 0.21 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.18 | -0.17 | 0.04 | 0.01 | -0.13 | 0.39 | -0.00 | 0.12 | 0.22 | -0.09 | -0.15 | 0.31 | -0.07 | 0.19 | 0.43 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.02 | 0.38 | 0.04% | 0.43% | 3.4% |
| 2 | -0.03 | 0.30 | -0.05% | 0.36% | 2.9% |
| 5 | -0.07 | 0.25 | -0.12% | 0.34% | 2.7% |
| 10 | -0.10 | 0.22 | -0.17% | 0.32% | 2.5% |
| 20 | -0.12 | 0.19 | -0.21% | 0.30% | 2.4% |
| 40 | -0.06 | 0.25 | -0.10% | 0.29% | 2.3% |
| 60 | -0.03 | 0.27 | -0.06% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.72 | 0.69 | 0.67 | 0.66 | 0.65 | 0.64 | 0.63 | 0.62 | 0.60 | 0.58 | 0.58 | 0.58 | 0.57 | 0.56 | 0.56 | 0.55 | 0.55 | 0.54 | 0.54 | 0.54 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.64 | -0.53 | -1.04 | -0.53 | -1.04 | -0.53 | -1.04 |
| 2013 | 0.50 | -0.28 | -0.84 | -0.28 | -0.84 | -0.28 | -0.84 |
| 2014 | 1.04 | 1.00 | 0.53 | 1.00 | 0.53 | 1.00 | 0.53 |
| 2015 | 0.99 | 1.22 | 0.82 | 1.22 | 0.82 | 1.22 | 0.82 |
| 2016 | 0.43 | -0.22 | -0.60 | -0.22 | -0.60 | -0.22 | -0.60 |
| 2017 | 1.20 | 0.93 | 0.56 | 0.93 | 0.56 | 0.93 | 0.56 |
| 2018 | 0.95 | 1.20 | 0.82 | 1.20 | 0.82 | 1.20 | 0.82 |
| 2019 | -0.14 | -2.34 | -2.78 | -2.34 | -2.78 | -2.34 | -2.78 |
| 2020 | 0.10 | -0.65 | -0.93 | -0.65 | -0.93 | -0.65 | -0.93 |
| 2021 | 1.47 | 2.70 | 2.42 | 2.70 | 2.42 | 2.70 | 2.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.38

- Top 1% of name-days: -211% of the gross P&L (12% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.00% against 0.71%).
- Against the market: long side 0.54% a year (Sharpe 0.36), short side 0.16% (Sharpe 0.11; positive = its names lagged the market); long share 77%. Raw: long 8.41%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.20% | 0.22 | 0.32 |
| mid | 60% | 0.43% | 0.45 | 0.34 |
| high | 12% | 0.08% | 0.09 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.058% | -8.1% | 2328 |
| ALNY@2004-05-28 | ALNY | -0.054% | -7.5% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.045% | 6.2% | 989 |
| NFLX@2004-01-02 | NFLX | -0.044% | -6.2% | 2517 |
| NBIX@2004-01-02 | NBIX | -0.042% | -5.9% | 2392 |
| SPWRA@2008-09-30 | SPWR | 0.040% | 5.6% | 2331 |
| X@2004-01-02 | X | -0.040% | -5.6% | 2517 |
| EXAS@2004-01-02 | EXAS | 0.038% | 5.4% | 2412 |
| FLGT@2016-09-29 | FLGT | 0.038% | 5.3% | 442 |
| SAM@2004-01-02 | SAM | 0.035% | 4.9% | 2481 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00128 | 199.7% | -0.2548% | -3.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00124 | 171.6% | -0.2123% | -3.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00098 | 170.8% | -0.1667% | -2.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00179 | -92.8% | 0.1659% | 2.3% | yes |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00058 | 281.1% | -0.1642% | -2.3% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00241 | 66.2% | 0.1592% | 2.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00097 | 151.2% | -0.1468% | -2.1% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00159 | 91.1% | 0.1450% | 2.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00048 | 295.4% | -0.1430% | -2.0% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00163 | 81.1% | -0.1319% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.68 | 0.80 | 0.69 |

## Trials

Trials in this window, every evaluation counted: **82,672**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
