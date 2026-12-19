# r2_pa60_ll_dimson_multilag

Dimson multi-lag catch-up: (f_ind + f_cl) / sd, f_A = sum over lags 2-4 of b_k x the aggregate's move of t-1, t-2, t-3 (industry and cluster, leave-one-out, net of market); b_k from a 252-session OLS refitted every 5 sessions, shrunk to the tier x sic2 median.

Family PX-A, catalogue idea PA60; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.13** |
| Sharpe, gross, unsmoothed | -0.53 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.12 / -0.53 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.21 / -0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -452% / 13% / -406% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.84 |
| IC t-stat (Newey-West, 10 lags) | -1.28 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0016 / -1.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.72 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | -2.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.80 |
| Sharpe, net, traded one session later | -2.31 |
| Sharpe, net of the cost model ($100M) | -5.31 |
| annual return, net of 5 bps | -3.87% |
| daily turnover | 18.3% |
| cost-model cost a year | 7.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.94% / -0.39% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.13 | 0.37 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.53 | -0.52 |
| residual Sharpe after momentum and reversal | -0.12 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | -0.21 | 0.32 |
| rank IC x 100 | -0.16 | -0.16 |
| IC t-stat | -1.28 | -1.09 |
| P&L t-stat, gross, unsmoothed | -0.72 | -0.78 |
| Sharpe, gross, best-net half-life | -0.83 | -0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -2.42 | -1.52 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.13 | **-0.12** | -0.02 | -0.00 | 0.00 |
| unsmoothed (h0) | -0.53 | -0.53 | -0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.08 | -0.05 | 0.14 | -0.09 | 0.06 | -0.06 | -0.04 | -0.03 | -0.05 | 0.00 | 0.09 | -0.00 | 0.10 | 0.02 | 0.05 | -2.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -13.09 | -0.53 | -18.19% | 17.21% | 136.6% |
| 2 | -7.11 | -0.20 | -10.73% | 10.18% | 80.8% |
| 5 | -4.80 | -0.13 | -7.45% | 7.00% | 55.6% |
| 10 | -3.63 | -0.16 | -5.63% | 5.12% | 40.7% |
| 20 | -2.84 | -0.29 | -4.39% | 3.69% | 29.3% |
| 40 | -2.53 | -0.64 | -3.95% | 2.70% | 21.4% |
| 60 | -2.42 | -0.83 | -3.87% | 2.30% | 18.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | 0.10 | -0.14 | -0.09 | 0.10 | 0.00 | -0.02 | 0.03 | -0.06 | -0.14 | -0.04 | 0.12 | 0.05 | 0.11 | -0.09 | -0.07 | -0.19 | 0.03 | 0.21 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.33 | -1.46 | -5.81 | -1.70 | -13.35 | -1.14 | -2.79 |
| 2023 | 0.02 | 1.44 | -3.66 | 0.82 | -12.91 | -0.55 | -2.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.13

- Top 1% of name-days: -452% of the gross P&L (13% of the absolute contributions); top 10 names: -406%.
- Returns clipped at ±30%: gross Sharpe -0.21 (return a year -0.31% against -0.20%).
- Against the market: long side 0.38% a year (Sharpe 0.32), short side -0.57% (Sharpe -0.48; positive = its names lagged the market); long share -212%. Raw: long 1.30%, short -1.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -383% | 0.78% | 0.69 | 0.34 |
| mid | 485% | -0.99% | -1.05 | 0.32 |
| high | -2% | 0.00% | 0.01 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.175% | -85.9% | 474 |
| PLL@2020-09-28 | PLL | 0.164% | -80.2% | 365 |
| AI@2020-12-09 | AI | 0.151% | -73.8% | 385 |
| AFRM@2021-01-13 | AFRM | -0.144% | 70.5% | 365 |
| AMC@2013-12-18 | AMC | 0.139% | -68.0% | 395 |
| BBBY@2004-01-02 | BBBY | -0.133% | 65.1% | 182 |
| CCXI@2012-02-08 | CCXI | 0.127% | -62.3% | 171 |
| TPIC@2016-07-22 | TPIC | 0.119% | -58.4% | 439 |
| ZNTL@2020-04-03 | ZNTL | 0.117% | -57.2% | 345 |
| LYFT@2019-03-29 | LYFT | 0.114% | -55.8% | 488 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00264 | 93.9% | -0.2476% | 61.0% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00203 | 109.2% | 0.2213% | -54.5% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00094 | 198.9% | 0.1869% | -46.0% |  |
| 2023-06-20 | DICE@2021-09-15 | DICE | -0.00449 | 37.2% | -0.1669% | 41.1% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00135 | 118.4% | 0.1598% | -39.4% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00190 | 79.2% | -0.1504% | 37.0% |  |
| 2022-03-01 | VRM@2020-06-09 | VRM | -0.00319 | -46.5% | 0.1485% | -36.6% |  |
| 2022-08-19 | BBBY@2004-01-02 | BBBY | 0.00320 | -40.5% | -0.1297% | 31.9% |  |
| 2023-03-07 | PTGX@2016-08-11 | PTGX | -0.00229 | 51.9% | -0.1189% | 29.3% |  |
| 2022-07-20 | AFRM@2021-01-13 | AFRM | -0.00836 | 14.0% | -0.1170% | 28.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.53

- Top 1% of name-days: -51% of the gross P&L (12% of the absolute contributions); top 10 names: -67%.
- Returns clipped at ±30%: gross Sharpe -0.57 (return a year -0.77% against -0.73%).
- Against the market: long side 0.30% a year (Sharpe 0.30), short side -1.03% (Sharpe -1.01; positive = its names lagged the market); long share -40%. Raw: long 1.22%, short -1.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -69% | 0.51% | 0.52 | 0.34 |
| mid | 109% | -0.80% | -0.95 | 0.32 |
| high | 60% | -0.44% | -0.52 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.186% | -25.4% | 474 |
| RETA@2016-05-26 | RETA | 0.125% | -17.0% | 384 |
| EDIT@2016-02-03 | EDIT | -0.111% | 15.1% | 501 |
| EBS@2006-11-15 | EBS | -0.109% | 14.8% | 419 |
| TDS@2004-01-02 | TDS | 0.103% | -14.1% | 501 |
| TTGT@2007-05-17 | TTGT | 0.101% | -13.7% | 478 |
| USM@2004-01-02 | USM | 0.098% | -13.3% | 501 |
| VUZI@2015-01-28 | VUZI | -0.097% | 13.2% | 208 |
| LMND@2020-07-02 | LMND | 0.096% | -13.1% | 468 |
| RLAY@2020-07-16 | RLAY | 0.095% | -13.0% | 237 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00154 | 87.5% | 0.1347% | -9.2% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00177 | -74.6% | 0.1321% | -9.1% |  |
| 2023-07-21 | DWAC@2021-09-30 | DWAC | 0.00229 | 50.3% | 0.1149% | -7.9% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | -0.00168 | 66.3% | -0.1117% | 7.7% |  |
| 2023-10-10 | AKRO@2019-06-20 | AKRO | 0.00164 | -62.6% | -0.1029% | 7.1% |  |
| 2023-05-24 | ANF@2004-01-02 | ANF | -0.00306 | 31.1% | -0.0950% | 6.5% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00114 | 82.8% | -0.0944% | 6.5% |  |
| 2023-06-08 | CVNA@2017-04-28 | CVNA | 0.00161 | 56.0% | 0.0904% | -6.2% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | 0.00114 | 75.9% | 0.0868% | -6.0% |  |
| 2022-11-10 | TBRG@2018-07-17 | RPAY | -0.00159 | 50.7% | -0.0807% | 5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.21 | -0.29 |

## Trials

Trials in this window, every evaluation counted: **7,092**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
