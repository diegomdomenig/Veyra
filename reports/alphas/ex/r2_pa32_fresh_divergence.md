# r2_pa32_fresh_divergence

Minus the mean over the stock's 5 distance pairs (same sic2, lowest sum of squared normalised-price gaps over 252 sessions, re-formed every 21) of z exp(-age / 5) on gaps with |z| >= 1.5, age = sessions since |z| rose through 1.5; bars to t-1.

Family PX-A, catalogue idea PA32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.52 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.57 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 97% / 11% / -6% |
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -0.52 |
| IC t-stat (Newey-West, 10 lags) | -1.42 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0018 / -1.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.51 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.48 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -0.84% |
| daily turnover | 7.5% |
| cost-model cost a year | 2.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / -0.24% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.49 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.56 | 0.49 |
| residual Sharpe after momentum and reversal | 0.52 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.50 |
| rank IC x 100 | -0.18 | -0.20 |
| IC t-stat | -1.42 | -1.36 |
| P&L t-stat, gross, unsmoothed | 1.51 | 1.39 |
| Sharpe, gross, best-net half-life | 0.12 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.08 |
| best-net half-life | 10 | 10 |
| style R² | 0.74 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.56 | **0.52** | -0.31 | 0.42 | 0.71 |
| unsmoothed (h0) | 0.56 | 0.52 | -0.31 | 0.42 | 0.71 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.31 | -0.09 | -0.09 | 0.07 | 0.17 | -0.71 | -0.28 | -0.22 | -0.34 | 0.30 | 0.35 | 0.28 | 0.27 | -0.18 | 0.74 | -0.97 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.48 | 0.56 | -3.75% | 4.92% | 39.0% |
| 2 | -0.53 | 0.37 | -1.46% | 2.23% | 17.7% |
| 5 | -0.31 | 0.25 | -0.90% | 1.37% | 10.9% |
| 10 | -0.27 | 0.12 | -0.84% | 0.95% | 7.5% |
| 20 | -0.31 | -0.03 | -1.03% | 0.68% | 5.4% |
| 40 | -0.37 | -0.16 | -1.35% | 0.52% | 4.1% |
| 60 | -0.41 | -0.22 | -1.55% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | -0.21 | -0.21 | -0.29 | -0.26 | -0.24 | -0.24 | -0.24 | -0.24 | -0.25 | -0.19 | -0.20 | -0.25 | -0.28 | -0.26 | -0.26 | -0.26 | -0.28 | -0.36 | -0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | 2.80 | -0.26 | 2.80 | -0.26 | 1.52 | 1.00 |
| 2013 | -0.17 | 0.22 | -3.78 | 0.22 | -3.78 | -0.14 | -0.82 |
| 2014 | -0.20 | -0.15 | -3.21 | -0.15 | -3.21 | -0.06 | -0.64 |
| 2015 | -0.83 | -1.48 | -4.18 | -1.48 | -4.18 | -1.62 | -2.08 |
| 2016 | 0.04 | 1.04 | -1.81 | 1.04 | -1.81 | 1.65 | 1.10 |
| 2017 | -0.26 | -0.13 | -3.26 | -0.13 | -3.26 | -0.55 | -1.07 |
| 2018 | -0.54 | -0.13 | -3.02 | -0.13 | -3.02 | -0.78 | -1.27 |
| 2019 | 0.11 | 0.51 | -2.08 | 0.51 | -2.08 | 0.66 | 0.22 |
| 2020 | -0.15 | 1.30 | 0.33 | 1.30 | 0.33 | 0.38 | 0.18 |
| 2021 | -0.32 | 0.95 | -1.13 | 0.95 | -1.13 | 0.00 | -0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.56

- Top 1% of name-days: 97% of the gross P&L (11% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.43% against 1.42%).
- Against the market: long side 1.01% a year (Sharpe 0.77), short side 0.41% (Sharpe 0.30; positive = its names lagged the market); long share 71%. Raw: long 8.90%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.71% | 0.71 | 0.33 |
| mid | 26% | 0.37% | 0.36 | 0.33 |
| high | 24% | 0.34% | 0.31 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.049% | -3.4% | 2273 |
| SEDG@2015-03-26 | SEDG | -0.030% | -2.1% | 1446 |
| ICPT@2012-10-11 | ICPT | -0.030% | -2.1% | 1987 |
| GHQ@2008-03-20 | IRDM | 0.027% | 1.9% | 2495 |
| MGNX@2013-10-10 | MGNX | 0.027% | 1.9% | 1485 |
| AMC@2013-12-18 | AMC | -0.027% | -1.9% | 1464 |
| SPN@2004-01-02 | SPN | 0.026% | 1.8% | 1756 |
| ITMN@2004-01-02 | ITMN | 0.026% | 1.8% | 672 |
| FPRX@2013-09-18 | FPRX | -0.025% | -1.8% | 1151 |
| TDSC@2004-01-02 | DDD | -0.025% | -1.7% | 2406 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00118 | 170.8% | 0.2012% | 1.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00071 | 281.1% | -0.2000% | -1.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00084 | 171.6% | 0.1442% | 1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00102 | 130.4% | 0.1327% | 0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00087 | 151.2% | 0.1316% | 0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00087 | 145.0% | 0.1264% | 0.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00093 | 134.8% | -0.1255% | -0.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00105 | 119.6% | 0.1255% | 0.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00126 | 95.2% | -0.1196% | -0.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00114 | 99.8% | -0.1142% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.21 | -0.25 |

## Trials

Trials in this window, every evaluation counted: **73,159**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
