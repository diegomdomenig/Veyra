# r2_pr58_liq_shock__px_ctrl

Control: mean log price over 21 sessions minus over the 252 before.

Family PX-R, catalogue idea PR58; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.17 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.38 / 0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -56% / 14% / 24% |
| rank IC (1 session ahead), mean | 0.0081 |
| IC information ratio, annualised | 1.13 |
| IC t-stat (Newey-West, 10 lags) | 3.63 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0081 / 3.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.60 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 1.32% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.28% / 0.63% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.17 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.18 | 0.03 |
| residual Sharpe after momentum and reversal | 0.17 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.17 |
| rank IC x 100 | 0.81 | 0.88 |
| IC t-stat | 3.63 | 3.21 |
| P&L t-stat, gross, unsmoothed | 0.60 | 0.09 |
| Sharpe, gross, best-net half-life | 0.39 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.92 | 0.85 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.39 | **0.17** | 1.05 | -0.01 | 0.97 |
| unsmoothed (h0) | 0.18 | -0.28 | 1.00 | -0.15 | 0.91 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.17 | 0.18 | 0.02 | -0.04 | -0.01 | 0.93 | -0.00 | 0.40 | 0.18 | -0.37 | -0.38 | -0.28 | -0.30 | 0.29 | 0.92 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.03 | 0.18 | 0.14% | 0.48% | 3.8% |
| 2 | 0.07 | 0.21 | 0.32% | 0.42% | 3.4% |
| 5 | 0.11 | 0.25 | 0.53% | 0.40% | 3.1% |
| 10 | 0.16 | 0.29 | 0.76% | 0.37% | 2.9% |
| 20 | 0.21 | 0.33 | 1.01% | 0.35% | 2.7% |
| 40 | 0.25 | 0.37 | 1.19% | 0.33% | 2.6% |
| 60 | 0.27 | 0.39 | 1.32% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.81 | 0.82 | 0.82 | 0.83 | 0.84 | 0.86 | 0.87 | 0.88 | 0.87 | 0.88 | 0.89 | 0.90 | 0.91 | 0.91 | 0.91 | 0.93 | 0.93 | 0.94 | 0.94 | 0.94 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 0.19 | 0.03 | -0.62 | -0.82 | 0.19 | 0.03 |
| 2013 | 0.72 | 0.96 | 0.77 | 1.01 | 0.76 | 0.96 | 0.77 |
| 2014 | 0.43 | 0.47 | 0.27 | 0.49 | 0.25 | 0.47 | 0.27 |
| 2015 | 2.12 | 1.31 | 1.21 | 1.14 | 1.00 | 1.31 | 1.21 |
| 2016 | -0.24 | -1.35 | -1.48 | -1.45 | -1.66 | -1.35 | -1.48 |
| 2017 | 0.75 | 0.86 | 0.71 | 0.48 | 0.29 | 0.86 | 0.71 |
| 2018 | 1.40 | 0.69 | 0.55 | 1.07 | 0.89 | 0.69 | 0.55 |
| 2019 | 0.26 | -0.16 | -0.28 | -0.40 | -0.56 | -0.16 | -0.28 |
| 2020 | 1.24 | 0.41 | 0.34 | 0.01 | -0.08 | 0.41 | 0.34 |
| 2021 | 1.15 | 0.95 | 0.83 | 0.53 | 0.36 | 0.95 | 0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.39

- Top 1% of name-days: -56% of the gross P&L (14% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 1.80% against 1.89%).
- Against the market: long side 1.28% a year (Sharpe 0.44), short side 0.63% (Sharpe 0.27; positive = its names lagged the market); long share 67%. Raw: long 9.13%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | -0.04% | -0.03 | 0.34 |
| mid | 72% | 1.36% | 0.65 | 0.35 |
| high | 31% | 0.58% | 0.29 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.059% | 3.1% | 695 |
| ENPH@2012-03-30 | ENPH | 0.048% | 2.5% | 989 |
| FLGT@2016-09-29 | FLGT | 0.046% | 2.4% | 442 |
| SHOP@2015-05-21 | SHOP | 0.045% | 2.4% | 1407 |
| IMMU@2004-01-02 |  | 0.044% | 2.3% | 926 |
| CCw@2015-06-19 | CC | 0.043% | 2.3% | 1385 |
| GPAC@2015-10-29 | PRPL | 0.042% | 2.2% | 442 |
| PCYC@2004-01-02 |  | 0.041% | 2.2% | 857 |
| SDRL@2010-04-15 | SDRL | 0.039% | 2.1% | 1151 |
| OMI@2004-01-02 | OMI | 0.038% | 2.0% | 2367 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00250 | 140.1% | 0.3509% | 1.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00157 | 199.7% | 0.3138% | 1.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00107 | 281.1% | 0.3020% | 1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00106 | 230.9% | -0.2457% | -1.3% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00347 | 68.6% | 0.2383% | 1.3% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00207 | 103.9% | 0.2151% | 1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00144 | 145.0% | 0.2082% | 1.1% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00183 | 101.1% | 0.1852% | 1.0% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00251 | 70.5% | 0.1768% | 0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00088 | 193.5% | -0.1702% | -0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.18

- Top 1% of name-days: -165% of the gross P&L (13% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.80% against 0.86%).
- Against the market: long side 0.83% a year (Sharpe 0.30), short side 0.05% (Sharpe 0.02; positive = its names lagged the market); long share 94%. Raw: long 8.69%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -28% | -0.24% | -0.15 | 0.34 |
| mid | 88% | 0.76% | 0.39 | 0.35 |
| high | 40% | 0.34% | 0.17 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 |  | 0.046% | 5.3% | 926 |
| AXSM@2015-11-19 | AXSM | 0.046% | 5.3% | 695 |
| MGNX@2013-10-10 | MGNX | -0.042% | -4.8% | 1742 |
| AMC@2013-12-18 | AMC | 0.041% | 4.7% | 1491 |
| ENPH@2012-03-30 | ENPH | 0.039% | 4.5% | 989 |
| GPAC@2015-10-29 | PRPL | 0.039% | 4.5% | 442 |
| CCw@2015-06-19 | CC | 0.038% | 4.4% | 1385 |
| PBYI@2012-10-19 | PBYI | -0.037% | -4.3% | 1951 |
| ARIA@2004-01-02 |  | 0.036% | 4.2% | 1256 |
| PCYC@2004-01-02 |  | 0.036% | 4.2% | 857 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00097 | 295.4% | -0.2859% | -3.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00192 | 140.1% | 0.2694% | 3.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00379 | 68.6% | 0.2598% | 3.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00128 | 199.7% | 0.2552% | 3.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00089 | 281.1% | 0.2499% | 2.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00103 | 230.9% | -0.2374% | -2.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00176 | 130.0% | -0.2289% | -2.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00114 | 171.6% | -0.1955% | -2.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00200 | 95.2% | 0.1901% | 2.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00118 | 145.0% | 0.1711% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.65 | 0.79 | 1.12 |

## Trials

Trials in this window, every evaluation counted: **36,612**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
