# r2_pr37_max_on_vs_id__onmkt_xcum

Minus market-adjusted overnight MAX ⟂ 21-session on and id returns.

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.87 / 0.87 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.92 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -26% / 12% / 0% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 1.53 |
| IC t-stat (Newey-West, 10 lags) | 5.05 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 5.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.02 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 0.31% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / 0.43% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.60 |
| best-gross half-life | 0 | 10 |
| Sharpe, gross, unsmoothed | 0.87 | 0.49 |
| residual Sharpe after momentum and reversal | 0.87 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.54 |
| rank IC x 100 | 0.28 | 0.08 |
| IC t-stat | 5.05 | 1.13 |
| P&L t-stat, gross, unsmoothed | 2.73 | 1.51 |
| Sharpe, gross, best-net half-life | 0.64 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | -0.01 |
| best-net half-life | 60 | 40 |
| style R² | 0.17 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.87 | **0.87** | 0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.87 | 0.87 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.20 | -0.24 | -0.16 | 0.02 | 0.03 | 0.07 | 0.10 | 0.14 | 0.14 | 0.05 | -0.16 | -0.25 | -0.03 | -0.12 | 0.06 | 0.17 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.02 | 0.87 | -1.39% | 2.32% | 18.4% |
| 2 | -0.39 | 0.80 | -0.54% | 1.38% | 11.0% |
| 5 | -0.13 | 0.84 | -0.18% | 1.10% | 8.8% |
| 10 | 0.03 | 0.85 | 0.04% | 0.92% | 7.3% |
| 20 | 0.11 | 0.78 | 0.17% | 0.75% | 5.9% |
| 40 | 0.18 | 0.71 | 0.29% | 0.60% | 4.8% |
| 60 | 0.18 | 0.64 | 0.31% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.26 | 0.23 | 0.23 | 0.23 | 0.25 | 0.27 | 0.29 | 0.28 | 0.24 | 0.23 | 0.21 | 0.21 | 0.21 | 0.19 | 0.19 | 0.19 | 0.15 | 0.13 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 0.53 | -1.79 | 0.53 | -1.79 | 0.43 | -0.08 |
| 2013 | 0.37 | 2.31 | 0.01 | 2.31 | 0.01 | 1.69 | 1.21 |
| 2014 | 0.38 | 0.63 | -1.36 | 0.63 | -1.36 | 0.82 | 0.34 |
| 2015 | -0.05 | -0.15 | -2.04 | -0.15 | -2.04 | 0.50 | 0.03 |
| 2016 | 0.28 | 0.11 | -1.68 | 0.11 | -1.68 | 0.14 | -0.29 |
| 2017 | 0.38 | 0.80 | -1.57 | 0.80 | -1.57 | 0.01 | -0.51 |
| 2018 | 0.16 | 1.50 | -0.73 | 1.50 | -0.73 | 2.41 | 1.91 |
| 2019 | 0.34 | -0.07 | -2.14 | -0.07 | -2.14 | 0.32 | -0.22 |
| 2020 | 0.70 | 2.92 | 1.50 | 2.92 | 1.50 | 1.14 | 0.77 |
| 2021 | -0.01 | -0.15 | -1.78 | -0.15 | -1.78 | -0.92 | -1.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.87

- Top 1% of name-days: -26% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 1.20% against 1.18%).
- Against the market: long side 0.80% a year (Sharpe 1.05), short side 0.41% (Sharpe 0.47; positive = its names lagged the market); long share 66%. Raw: long 8.66%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.26% | 0.33 | 0.34 |
| mid | 51% | 0.60% | 0.77 | 0.34 |
| high | 27% | 0.31% | 0.44 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | 0.036% | 3.0% | 2464 |
| PI@2016-07-21 | PI | -0.031% | -2.6% | 1113 |
| ICPT@2012-10-11 | ICPT | -0.030% | -2.5% | 2014 |
| TDSC@2004-01-02 | DDD | -0.027% | -2.3% | 2434 |
| TLRY@2018-07-19 | TLRY | 0.027% | 2.3% | 588 |
| PTCT@2013-06-20 | PTCT | 0.027% | 2.3% | 1826 |
| NUVA@2004-05-13 | NUVA | 0.027% | 2.3% | 2517 |
| YELL@2004-01-02 | YRCW | -0.026% | -2.2% | 1386 |
| RH@2012-11-02 | RH | 0.024% | 2.0% | 2055 |
| ARRY@2004-01-02 |  | -0.023% | -1.9% | 1023 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00112 | 193.5% | -0.2161% | -1.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00117 | 172.2% | -0.2019% | -1.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00139 | 140.1% | -0.1954% | -1.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00062 | 281.1% | -0.1732% | -1.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00089 | 170.8% | -0.1522% | -1.3% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00159 | 75.0% | -0.1191% | -1.0% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00159 | 74.6% | -0.1189% | -1.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00124 | -92.8% | 0.1154% | 1.0% | yes |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00078 | 145.0% | 0.1128% | 1.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00094 | 119.6% | -0.1125% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.32 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **19,672**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
