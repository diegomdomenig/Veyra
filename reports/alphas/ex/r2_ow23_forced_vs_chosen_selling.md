# r2_ow23_forced_vs_chosen_selling

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); z(FS) - z(CS), ROLL, live 63 sessions (catalogue a).

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.15** |
| Sharpe, gross, unsmoothed | -0.15 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.20 / -0.20 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.18 / -0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -47% / 17% / -86% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.34 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.51 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.65 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.85 |
| Sharpe, net, traded one session later | -0.67 |
| Sharpe, net of the cost model ($100M) | -1.18 |
| annual return, net of 5 bps | -1.02% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.23% / -0.06% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.15 | -0.00 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.15 | -0.00 |
| residual Sharpe after momentum and reversal | -0.20 | -0.09 |
| Sharpe, gross, returns clipped at ±30% | -0.18 | -0.05 |
| rank IC x 100 | 0.02 | -0.12 |
| IC t-stat | 0.34 | -1.64 |
| P&L t-stat, gross, unsmoothed | -0.51 | -0.01 |
| Sharpe, gross, best-net half-life | -0.18 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.65 | -0.37 |
| best-net half-life | 10 | 20 |
| style R² | 0.10 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.15 | **-0.20** | 0.07 | -0.02 | 0.04 |
| unsmoothed (h0) | -0.15 | -0.20 | 0.07 | -0.02 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.03 | 0.00 | 0.03 | -0.06 | 0.11 | 0.20 | 0.01 | 0.02 | 0.09 | -0.05 | 0.02 | -0.00 | 0.12 | 0.00 | 0.10 | -0.92 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | -0.15 | -1.36% | 0.86% | 6.9% |
| 2 | -0.76 | -0.20 | -1.20% | 0.63% | 5.0% |
| 5 | -0.69 | -0.19 | -1.09% | 0.54% | 4.3% |
| 10 | -0.65 | -0.18 | -1.02% | 0.48% | 3.8% |
| 20 | -0.65 | -0.22 | -1.02% | 0.42% | 3.4% |
| 40 | -0.68 | -0.28 | -1.06% | 0.37% | 2.9% |
| 60 | -0.69 | -0.31 | -1.09% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.02 | 0.01 | 0.02 | 0.03 | 0.03 | 0.04 | 0.05 | 0.07 | 0.08 | 0.09 | 0.09 | 0.10 | 0.10 | 0.10 | 0.09 | 0.08 | 0.07 | 0.08 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | -0.47 | -1.35 | -0.47 | -1.35 | -0.69 | -1.26 |
| 2013 | 0.05 | 0.95 | -0.11 | 0.95 | -0.11 | 0.30 | -0.33 |
| 2014 | 0.04 | -0.61 | -1.42 | -0.61 | -1.42 | -0.58 | -1.13 |
| 2015 | 0.18 | 0.38 | -0.38 | 0.38 | -0.38 | 0.54 | 0.03 |
| 2016 | -0.34 | -1.27 | -2.00 | -1.27 | -2.00 | -1.62 | -2.08 |
| 2017 | 0.30 | -0.17 | -0.91 | -0.17 | -0.91 | -0.18 | -0.66 |
| 2018 | -0.16 | 0.61 | -0.21 | 0.61 | -0.21 | 0.02 | -0.55 |
| 2019 | 0.12 | 0.05 | -0.63 | 0.05 | -0.63 | 0.02 | -0.45 |
| 2020 | 0.13 | -0.30 | -0.77 | -0.30 | -0.77 | 0.28 | -0.05 |
| 2021 | -0.14 | -0.30 | -0.93 | -0.30 | -0.93 | -0.19 | -0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.15

- Top 1% of name-days: -47% of the gross P&L (17% of the absolute contributions); top 10 names: -86%.
- Returns clipped at ±30%: gross Sharpe -0.18 (return a year -0.27% against -0.25%).
- Against the market: long side -0.27% a year (Sharpe -0.20), short side 0.01% (Sharpe 0.01; positive = its names lagged the market); long share 105%. Raw: long 7.59%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 112% | -0.27% | -0.25 | 0.33 |
| mid | -100% | 0.25% | 0.22 | 0.36 |
| high | 89% | -0.22% | -0.26 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | 0.066% | -27.1% | 2181 |
| ZGNX@2010-11-23 | ZGNX | 0.057% | -23.1% | 1574 |
| X@2004-01-02 | X | 0.049% | -20.1% | 2517 |
| ATI@2004-01-02 | ATI | -0.043% | 17.5% | 2517 |
| ATRA@2014-10-16 | ATRA | 0.042% | -17.3% | 1574 |
| DDS@2004-01-02 | DDS | 0.042% | -17.2% | 2517 |
| CCXI@2012-02-08 | CCXI | -0.042% | 17.1% | 483 |
| WVE@2015-11-11 | WVE | -0.042% | 17.1% | 632 |
| NNBR@2004-02-06 | NNBR | 0.041% | -16.9% | 1153 |
| LCC@2005-09-27 | AAL | 0.038% | -15.7% | 2516 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00174 | 172.2% | 0.2998% | -12.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00098 | 281.1% | -0.2743% | 11.2% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00262 | 99.8% | 0.2612% | -10.7% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00210 | 106.0% | 0.2227% | -9.1% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00240 | -89.9% | 0.2157% | -8.8% | yes |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00220 | 92.5% | 0.2034% | -8.3% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00267 | 74.6% | -0.1994% | 8.1% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00243 | 81.6% | -0.1982% | 8.1% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00224 | 87.3% | -0.1954% | 8.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00111 | 171.6% | -0.1896% | 7.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.02 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **23,256**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
