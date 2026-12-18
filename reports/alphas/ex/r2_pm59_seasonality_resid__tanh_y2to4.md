# r2_pm59_seasonality_resid__tanh_y2to4

Mean of tanh(W_k / (sig_e sqrt(21))) over years 2-4: squashed magnitude.

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.52 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.63 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -63% / 12% / 5% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.58 |
| IC t-stat (Newey-West, 10 lags) | 4.82 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 4.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.80 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.11 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.54% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.12% / 0.14% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.50 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.59 | 0.50 |
| residual Sharpe after momentum and reversal | 0.52 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.55 |
| rank IC x 100 | 0.38 | 0.47 |
| IC t-stat | 4.82 | 5.05 |
| P&L t-stat, gross, unsmoothed | 1.80 | 1.58 |
| Sharpe, gross, best-net half-life | 0.12 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.41 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.59 | **0.52** | 0.06 | 0.01 | 0.03 |
| unsmoothed (h0) | 0.59 | 0.52 | 0.06 | 0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.09 | 0.09 | 0.09 | -0.04 | -0.03 | 0.34 | 0.01 | 0.54 | 0.02 | -0.32 | -0.38 | -0.23 | -0.27 | 0.27 | 0.41 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.11 | 0.59 | -3.38% | 4.08% | 32.4% |
| 2 | -0.83 | 0.44 | -1.38% | 1.86% | 14.7% |
| 5 | -0.55 | 0.35 | -0.96% | 1.32% | 10.5% |
| 10 | -0.46 | 0.25 | -0.83% | 1.04% | 8.2% |
| 20 | -0.39 | 0.16 | -0.74% | 0.81% | 6.4% |
| 40 | -0.30 | 0.13 | -0.62% | 0.64% | 5.0% |
| 60 | -0.25 | 0.12 | -0.54% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.30 | 0.28 | 0.19 | 0.14 | 0.19 | 0.16 | 0.16 | 0.14 | 0.13 | 0.10 | 0.11 | 0.09 | 0.07 | 0.04 | 0.01 | 0.01 | -0.05 | -0.06 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 1.74 | -2.51 | 1.74 | -2.51 | 0.19 | -0.42 |
| 2013 | 0.43 | 1.44 | -3.02 | 1.44 | -3.02 | -1.83 | -2.51 |
| 2014 | 0.07 | 0.15 | -3.16 | 0.15 | -3.16 | 0.84 | 0.30 |
| 2015 | 0.86 | 3.12 | 0.04 | 3.12 | 0.04 | 1.99 | 1.49 |
| 2016 | 0.72 | 1.24 | -1.43 | 1.24 | -1.43 | -1.69 | -2.03 |
| 2017 | 1.05 | 3.12 | 0.12 | 3.12 | 0.12 | 0.49 | 0.05 |
| 2018 | 0.18 | 0.47 | -2.34 | 0.47 | -2.34 | -0.58 | -1.05 |
| 2019 | 0.09 | -0.41 | -3.29 | -0.41 | -3.29 | 0.18 | -0.18 |
| 2020 | 0.25 | -0.11 | -1.92 | -0.11 | -1.92 | 1.42 | 1.15 |
| 2021 | -0.27 | -1.99 | -3.91 | -1.99 | -3.91 | -0.23 | -0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.59

- Top 1% of name-days: -63% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.00% against 0.95%).
- Against the market: long side 0.59% a year (Sharpe 0.62), short side 0.34% (Sharpe 0.37; positive = its names lagged the market); long share 63%. Raw: long 8.47%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.42% | 0.48 | 0.34 |
| mid | 23% | 0.22% | 0.25 | 0.33 |
| high | 33% | 0.31% | 0.40 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.049% | -5.1% | 2285 |
| W@2014-10-02 | W | 0.037% | 3.9% | 1073 |
| ITMN@2004-01-02 |  | 0.032% | 3.3% | 691 |
| DXCM@2005-04-14 | DXCM | 0.030% | 3.1% | 2517 |
| TGTX@2013-05-30 | TGTX | -0.029% | -3.1% | 1249 |
| BW@2004-01-02 | MTRN | -0.029% | -3.1% | 2517 |
| STRP@2013-08-01 |  | 0.028% | 3.0% | 401 |
| PVH@2004-01-02 | PVH | -0.028% | -2.9% | 2517 |
| TRUP@2014-07-18 | TRUP | 0.028% | 2.9% | 946 |
| CACC@2004-01-02 | CACC | 0.027% | 2.8% | 2142 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00157 | 170.8% | 0.2675% | 2.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00160 | 112.4% | -0.1800% | -1.9% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00191 | -89.9% | 0.1716% | 1.8% | yes |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00093 | 171.6% | 0.1597% | 1.7% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00163 | 92.4% | 0.1508% | 1.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00124 | 114.4% | 0.1414% | 1.5% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | -0.00169 | 72.9% | -0.1232% | -1.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00125 | 98.0% | -0.1225% | -1.3% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00112 | 109.7% | -0.1224% | -1.3% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00111 | 106.0% | 0.1181% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.32 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **46,328**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
