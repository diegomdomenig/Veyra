# r2_ow23_forced_vs_chosen_selling__mf_h126

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); mutual-fund advisers, live 126 sessions, not ended by later reports.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.36 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.31 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -46% / 20% / -35% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.11 |
| IC t-stat (Newey-West, 10 lags) | -0.36 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.93 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.25% / 0.12% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.32 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.30 | 0.32 |
| residual Sharpe after momentum and reversal | 0.36 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.35 |
| rank IC x 100 | -0.02 | 0.01 |
| IC t-stat | -0.36 | 0.13 |
| P&L t-stat, gross, unsmoothed | 0.93 | 1.01 |
| Sharpe, gross, best-net half-life | 0.23 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | -0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.30 | **0.36** | -0.01 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.30 | 0.36 | -0.01 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.00 | -0.12 | -0.03 | 0.02 | -0.04 | -0.02 | 0.12 | -0.09 | 0.04 | 0.10 | 0.03 | 0.09 | 0.06 | -0.10 | 0.04 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.30 | -0.35% | 0.59% | 4.7% |
| 2 | -0.19 | 0.24 | -0.31% | 0.46% | 3.7% |
| 5 | -0.18 | 0.22 | -0.30% | 0.41% | 3.3% |
| 10 | -0.18 | 0.21 | -0.30% | 0.38% | 3.0% |
| 20 | -0.19 | 0.18 | -0.31% | 0.35% | 2.8% |
| 40 | -0.15 | 0.21 | -0.24% | 0.32% | 2.5% |
| 60 | -0.12 | 0.23 | -0.19% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.03 | -0.03 | -0.03 | -0.02 | -0.02 | -0.02 | -0.03 | -0.02 | -0.02 | -0.02 | -0.02 | -0.01 | 0.00 | 0.00 | 0.00 | -0.01 | -0.03 | -0.02 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.23 | -0.36 | -1.03 | -0.36 | -1.03 | -0.41 | -0.84 |
| 2013 | 0.22 | 0.91 | 0.34 | 0.91 | 0.34 | -0.95 | -1.36 |
| 2014 | -0.13 | -0.29 | -0.95 | -0.29 | -0.95 | -0.58 | -0.99 |
| 2015 | -0.45 | 0.24 | -0.38 | 0.24 | -0.38 | 0.75 | 0.34 |
| 2016 | -0.17 | -0.31 | -0.89 | -0.31 | -0.89 | 1.05 | 0.65 |
| 2017 | 0.38 | 2.16 | 1.58 | 2.16 | 1.58 | 0.72 | 0.30 |
| 2018 | -0.09 | -0.60 | -1.14 | -0.60 | -1.14 | -0.27 | -0.63 |
| 2019 | 0.13 | 1.00 | 0.54 | 1.00 | 0.54 | 0.62 | 0.26 |
| 2020 | 0.28 | -1.12 | -1.57 | -1.12 | -1.57 | -0.44 | -0.76 |
| 2021 | -0.19 | 1.23 | 0.91 | 1.23 | 0.91 | 1.39 | 1.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.30

- Top 1% of name-days: -46% of the gross P&L (20% of the absolute contributions); top 10 names: -35%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.50% against 0.50%).
- Against the market: long side 0.07% a year (Sharpe 0.06), short side 0.42% (Sharpe 0.29; positive = its names lagged the market); long share 15%. Raw: long 7.94%, short -7.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 96% | 0.48% | 0.41 | 0.34 |
| mid | -29% | -0.14% | -0.10 | 0.36 |
| high | 32% | 0.16% | 0.19 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.063% | 12.8% | 1595 |
| CHGO@2004-01-02 | BJRI | -0.055% | -11.1% | 2517 |
| DDS@2004-01-02 | DDS | 0.055% | 11.0% | 2517 |
| GPAC@2015-10-29 | PRPL | 0.053% | 10.7% | 442 |
| ABX@2004-01-02 | GOLD | -0.052% | -10.6% | 2517 |
| HOS@2004-03-26 | HOS | -0.051% | -10.3% | 1217 |
| CCXI@2012-02-08 | CCXI | -0.049% | -9.8% | 483 |
| AIMT@2015-08-06 |  | -0.047% | -9.4% | 945 |
| TTD@2016-09-21 | TTD | -0.047% | -9.4% | 1070 |
| MANH@2004-01-02 | MANH | -0.046% | -9.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00334 | 193.5% | 0.6454% | 13.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00282 | 171.6% | -0.4840% | -9.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00120 | 295.4% | -0.3537% | -7.2% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00299 | 103.9% | -0.3106% | -6.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00303 | 96.0% | -0.2913% | -5.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00119 | 230.9% | -0.2745% | -5.6% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00303 | 87.3% | 0.2647% | 5.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00267 | 95.9% | -0.2562% | -5.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00221 | 114.4% | 0.2524% | 5.1% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00255 | 91.1% | 0.2321% | 4.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | -0.02 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **25,706**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
