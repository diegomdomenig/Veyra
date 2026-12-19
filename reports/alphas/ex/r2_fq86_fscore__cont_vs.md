# r2_fq86_fscore__cont_vs

__cont sized by inverse volatility.

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.40 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.65 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -145% / 11% / 2% |
| rank IC (1 session ahead), mean | 0.0072 |
| IC information ratio, annualised | 2.59 |
| IC t-stat (Newey-West, 10 lags) | 7.79 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0072 / 7.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.64 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | 0.00 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | 0.12% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / 0.07% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.13 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.52 | 0.13 |
| residual Sharpe after momentum and reversal | 0.40 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.23 |
| rank IC x 100 | 0.72 | 0.88 |
| IC t-stat | 7.79 | 6.66 |
| P&L t-stat, gross, unsmoothed | 1.64 | 0.38 |
| Sharpe, gross, best-net half-life | 0.52 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | -0.15 |
| best-net half-life | 0 | 0 |
| style R² | 0.41 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.52 | **0.40** | 0.17 | -0.01 | 0.24 |
| unsmoothed (h0) | 0.52 | 0.40 | 0.17 | -0.01 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.19 | -0.16 | 0.06 | -0.01 | -0.14 | 0.42 | 0.01 | 0.13 | 0.22 | -0.11 | -0.17 | 0.25 | -0.09 | 0.18 | 0.41 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.08 | 0.52 | 0.12% | 0.47% | 3.7% |
| 2 | 0.04 | 0.45 | 0.06% | 0.41% | 3.2% |
| 5 | 0.00 | 0.40 | 0.00% | 0.38% | 3.1% |
| 10 | -0.03 | 0.36 | -0.05% | 0.37% | 2.9% |
| 20 | -0.06 | 0.33 | -0.09% | 0.35% | 2.8% |
| 40 | 0.01 | 0.40 | 0.02% | 0.33% | 2.7% |
| 60 | 0.05 | 0.44 | 0.08% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.72 | 0.69 | 0.67 | 0.66 | 0.65 | 0.64 | 0.63 | 0.62 | 0.60 | 0.58 | 0.58 | 0.58 | 0.57 | 0.56 | 0.56 | 0.55 | 0.55 | 0.54 | 0.54 | 0.54 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.64 | -0.22 | -0.86 | -0.22 | -0.86 | -0.22 | -0.86 |
| 2013 | 0.50 | -0.39 | -1.10 | -0.39 | -1.10 | -0.39 | -1.10 |
| 2014 | 1.04 | 1.12 | 0.44 | 1.12 | 0.44 | 1.12 | 0.44 |
| 2015 | 0.99 | 1.42 | 0.91 | 1.42 | 0.91 | 1.42 | 0.91 |
| 2016 | 0.43 | -0.01 | -0.46 | -0.01 | -0.46 | -0.01 | -0.46 |
| 2017 | 1.20 | 1.42 | 0.93 | 1.42 | 0.93 | 1.42 | 0.93 |
| 2018 | 0.95 | 1.47 | 1.00 | 1.47 | 1.00 | 1.47 | 1.00 |
| 2019 | -0.14 | -2.27 | -2.81 | -2.27 | -2.81 | -2.27 | -2.81 |
| 2020 | 0.10 | -0.80 | -1.12 | -0.80 | -1.12 | -0.80 | -1.12 |
| 2021 | 1.47 | 3.01 | 2.69 | 3.01 | 2.69 | 3.01 | 2.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.52

- Top 1% of name-days: -145% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 1.03% against 0.84%).
- Against the market: long side 0.75% a year (Sharpe 0.45), short side 0.07% (Sharpe 0.05; positive = its names lagged the market); long share 91%. Raw: long 8.62%, short -7.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.24% | 0.31 | 0.29 |
| mid | 63% | 0.53% | 0.68 | 0.33 |
| high | 8% | 0.07% | 0.08 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DPZ@2004-07-13 | DPZ | 0.048% | 5.7% | 2477 |
| ALNY@2004-05-28 | ALNY | -0.043% | -5.1% | 2517 |
| NFLX@2004-01-02 | NFLX | -0.040% | -4.7% | 2517 |
| IDXX@2004-01-02 | IDXX | 0.039% | 4.6% | 2517 |
| INTU@2004-01-02 | INTU | 0.038% | 4.5% | 2517 |
| CPRT@2004-01-02 | CPRT | 0.037% | 4.4% | 2517 |
| SAM@2004-01-02 | SAM | 0.036% | 4.3% | 2481 |
| AVII@2004-01-02 | SRPT | -0.034% | -4.0% | 2328 |
| ADP@2004-01-02 | ADP | -0.033% | -3.9% | 2517 |
| FLT@2010-12-15 | FLT | -0.033% | -3.9% | 2413 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00113 | 171.6% | -0.1938% | -2.3% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00191 | 66.2% | 0.1267% | 1.5% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00123 | 80.4% | -0.0990% | -1.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00034 | 281.1% | -0.0959% | -1.1% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00109 | 81.1% | -0.0884% | -1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00046 | 193.5% | -0.0884% | -1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00051 | 170.8% | -0.0879% | -1.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00075 | 114.4% | -0.0863% | -1.0% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00094 | -89.9% | 0.0849% | 1.0% | yes |
| 2020-03-18 | UCO@2004-01-02 | AROC | 0.00188 | -44.4% | -0.0835% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.68 | 0.80 | 0.69 |

## Trials

Trials in this window, every evaluation counted: **83,617**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
